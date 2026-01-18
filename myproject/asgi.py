import os
from django.core.asgi import get_asgi_application
from django.conf import settings

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')

# Initialize Django ASGI application
django_asgi_app = get_asgi_application()

# Wrap with StaticFilesHandler for local development (Uvicorn)
if settings.DEBUG:
    from django.contrib.staticfiles.handlers import ASGIStaticFilesHandler
    django_asgi_app = ASGIStaticFilesHandler(django_asgi_app)

# Import the FastAPI app
# We import AFTER Django setup to ensure apps are ready
from myproject.api import app as fastapi_app
from fastapi import FastAPI

# Create the root ASGI application
# This generic FastAPI instance acts as a router/dispatcher
application = FastAPI(title="Hybrid App", docs_url=None, redoc_url=None)

# Mount the specific API app at /api
# Requests to /api/* will be handled by FastAPI
application.mount("/api", fastapi_app)

# Mount Django at the root to handle everything else (Admin, Views, Styles)
# This must be the last mount
application.mount("/", django_asgi_app)
