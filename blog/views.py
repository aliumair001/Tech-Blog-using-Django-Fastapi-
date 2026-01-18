
# Create your views here.
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Post
from .forms import PostForm
from django.utils.text import slugify

def post_list(request):
    posts = Post.objects.filter(published=True)
    return render(request, 'blog/post_list.html', {'posts': posts})

def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)
    # Allow author to see their own unpublished posts
    if not post.published and post.author != request.user:
        from django.http import Http404
        raise Http404
    return render(request, 'blog/post_detail.html', {'post': post})

@login_required
def post_new(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.slug = slugify(post.title)
            # Handle duplicate slugs
            if Post.objects.filter(slug=post.slug).exists():
                from django.utils.crypto import get_random_string
                post.slug += "-" + get_random_string(4)
            post.save()
            from django.contrib import messages
            messages.success(request, "Post created successfully!")
            return redirect('blog:post_detail', slug=post.slug)
    else:
        form = PostForm()
    return render(request, 'blog/post_form.html', {'form': form, 'title': 'New Post'})

@login_required
def post_edit(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if request.user != post.author:
        messages.error(request, "You are not authorized to edit this post.")
        return redirect('blog:post_detail', slug=slug)
    
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            post = form.save(commit=False)
            post.slug = slugify(post.title)
             # Handle duplicate slugs
            if Post.objects.filter(slug=post.slug).exclude(pk=post.pk).exists():
                from django.utils.crypto import get_random_string
                post.slug += "-" + get_random_string(4)
            post.save()
            messages.success(request, "Post updated successfully!")
            return redirect('blog:post_detail', slug=post.slug)
    else:
        form = PostForm(instance=post)
    return render(request, 'blog/post_form.html', {'form': form, 'title': 'Edit Post'})

@login_required
def post_delete(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if request.user == post.author:
        post.delete()
    return redirect('blog:post_list')
