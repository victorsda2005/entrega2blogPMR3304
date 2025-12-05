from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.contrib import messages
from .models import Post
from .forms import PostForm

def post_list(request):
    posts = Post.objects.all().order_by('-criado_em')
    return render(request, 'backend/index.html', {'post_list': posts})

def search_post(request):
    query = request.GET.get('q', '')
    
    if query:
        posts = Post.objects.filter(titulo__icontains=query)
    else:
        posts = Post.objects.none()
    
    context = {
        'post_list': posts,
        'query': query
    }
    return render(request, 'backend/search.html', context)

def detail_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    return render(request, 'backend/detail.html', {'post': post})

def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save()
            messages.success(request, 'Post criado com sucesso!')
            return redirect('backend:detail', post_id=post.id)
    else:
        form = PostForm(initial={'criado_em': timezone.now()})
    
    return render(request, 'backend/create.html', {'form': form})

def update_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    
    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Post atualizado com sucesso!')
            return redirect('backend:detail', post_id=post.id)
    else:
        form = PostForm(instance=post)
    
    return render(request, 'backend/update.html', {'form': form, 'post': post})

def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    
    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Post deletado com sucesso!')
        return redirect('backend:index')
    
    return render(request, 'backend/delete.html', {'post': post})