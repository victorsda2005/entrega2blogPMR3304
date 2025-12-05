from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .models import Post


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
        
        post = Post.objects.create(
            titulo=request.POST.get('titulo', ''),
            conteudo=request.POST.get('conteudo', ''),
            criado_em=request.POST.get('criado_em', timezone.now())
        )
        return redirect('backend:detail', post_id=post.id)
    
    # Se for GET, mostra formulário vazio
    return render(request, 'backend/create.html')

# View para atualizar um post existente
def update_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    
    if request.method == 'POST':
        # Atualiza post sem validação
        post.titulo = request.POST.get('titulo', '')
        post.conteudo = request.POST.get('conteudo', '')
        
        criado_em = request.POST.get('criado_em')
        if criado_em:
            post.criado_em = criado_em
        
        post.save()
        return redirect('backend:detail', post_id=post.id)
    
    # Se for GET, mostra formulário preenchido
    return render(request, 'backend/update.html', {'post': post, 'editing': True})

# View para deletar um post
def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    
    if request.method == 'POST':
        post.delete()
        return redirect('backend:index')
    
    # Se for GET, mostra página de confirmação
    return render(request, 'backend/delete.html', {'post': post})