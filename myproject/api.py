from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from django.apps import apps
from django.conf import settings
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext

# --- Django Setup ---
if not apps.ready:
    import django
    django.setup()

from django.contrib.auth.models import User
from blog.models import Post
from asgiref.sync import sync_to_async

# --- Configuration ---
SECRET_KEY = settings.SECRET_KEY # Use Django's secret key
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
STATIC_OTP = "123456"

# --- Security Utils ---
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
security = HTTPBearer()

app = FastAPI(
    title="Blog API v2.3",
    description="Strict JWT Auth (HTTPBearer) & Blog with Images",
    version="2.3.0",
    docs_url="/docs",
    openapi_url="/openapi.json"
)

# --- Pydantic Models ---
class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str
    otp: str

class Token(BaseModel):
    access_token: str
    token_type: str

class PostSchema(BaseModel):
    id: int
    title: str
    slug: str
    content: str
    author_id: int
    published: bool
    image: Optional[str] = None # Return URL as string

    class Config:
        from_attributes = True

# --- Helpers ---
def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    
    # Sync to Async ORM call
    try:
        user = await sync_to_async(User.objects.get)(username=username)
    except User.DoesNotExist:
        raise credentials_exception
    return user

# --- Auth Endpoints ---

@app.post("/signup", status_code=status.HTTP_201_CREATED)
def signup(user: UserCreate):
    # Check if user exists (Sync call wrapped safely or allowed in threadpool)
    if User.objects.filter(username=user.username).exists():
        raise HTTPException(status_code=400, detail="Username already registered")
    
    # Basic password check for API signup (uses Django's validators internally if we used create_user properly)
    try:
        new_user = User.objects.create_user(
            username=user.username,
            email=user.email,
            password=user.password
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

    return {"message": "User created successfully", "id": new_user.id}

@app.post("/login", response_model=Token)
def login(user_data: UserLogin):
    # 1. Verify OTP
    if user_data.otp != STATIC_OTP:
        raise HTTPException(status_code=401, detail="Invalid OTP")

    # 2. Verify User
    try:
        user = User.objects.get(username=user_data.username)
    except User.DoesNotExist:
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    
    if not user.check_password(user_data.password):
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    
    # 3. Generate Token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

# --- Blog Endpoints ---

@app.get("/posts", response_model=List[PostSchema])
def get_posts(current_user: User = Depends(get_current_user)):
    posts = Post.objects.filter(published=True)
    # Pydantic will auto-map 'image' field. 
    # Note: image field in Django returns an ImageFieldFile object, which casts to string as path.
    # To get full URL, we might need a custom resolver, but path is okay for now or we rely on frontend to append MEDIA_URL.
    return list(posts)

@app.get("/posts/{slug}", response_model=PostSchema)
def get_post(slug: str, current_user: User = Depends(get_current_user)):
    from django.shortcuts import get_object_or_404
    post = get_object_or_404(Post, slug=slug, published=True)
    return post


