from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.utils import timezone
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib import messages
from django.db.models import Count
from .models import Post, Categoria
from .forms import PostForm, CommentForm

class PostListView(ListView):
    model = Post
    template_name = 'backend/index.html'
    context_object_name = 'post_list'
    ordering = ['-criado_em']
    paginate_by = 10  # Opcional: paginação

class PostSearchView(ListView):
    model = Post
    template_name = 'backend/search.html'
    context_object_name = 'post_list'
    
    def get_queryset(self):
        query = self.request.GET.get('q', '')
        if query:
            return Post.objects.filter(titulo__icontains=query)
        return Post.objects.none()
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q', '')
        return context

class PostDetailView(DetailView):
    model = Post
    template_name = 'backend/detail.html'
    context_object_name = 'post'
    pk_url_kwarg = 'post_id'

def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comentario = form.save(commit=False)
            comentario.post = post
            comentario.autor = request.user
            comentario.save()
            messages.success(request, 'Comentário adicionado com sucesso!')
            return redirect('backend:detail', post_id=post.id)
    else:
        form = CommentForm()
    
    return render(request, 'backend/comment.html', {'form': form, 'post': post})

class PostCreateView(SuccessMessageMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = 'backend/create.html'
    success_message = "Post criado com sucesso!"
    
    def get_success_url(self):
        return reverse_lazy('backend:detail', kwargs={'post_id': self.object.id})
    
    def get_initial(self):
        initial = super().get_initial()
        initial['criado_em'] = timezone.now()
        return initial

class PostUpdateView(SuccessMessageMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'backend/update.html'
    pk_url_kwarg = 'post_id'
    success_message = "Post atualizado com sucesso!"
    
    def get_success_url(self):
        return reverse_lazy('backend:detail', kwargs={'post_id': self.object.id})

class PostDeleteView(SuccessMessageMixin, DeleteView):
    model = Post
    template_name = 'backend/delete.html'
    pk_url_kwarg = 'post_id'
    context_object_name = 'post'
    success_url = reverse_lazy('backend:index')
    success_message = "Post deletado com sucesso!"
    
    def delete(self, request, *args, **kwargs):
        messages.success(self.request, self.success_message)
        return super().delete(request, *args, **kwargs)

class CategoriaListView(ListView):
    model = Categoria
    template_name = 'backend/categoria_list.html'
    context_object_name = 'categorias'
    
    def get_queryset(self):
        return Categoria.objects.annotate(
            num_posts=Count('post', distinct=True)
        ).order_by('nome')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_posts'] = Post.objects.count()
        return context

class CategoriaDetailView(ListView):
    model = Post
    template_name = 'backend/categoria_detail.html'
    context_object_name = 'post_list'
    paginate_by = 10
    
    def get_queryset(self):
        self.categoria = get_object_or_404(Categoria, id=self.kwargs['categoria_id'])
        return Post.objects.filter(categorias=self.categoria).order_by('-criado_em')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categoria'] = self.categoria
        context['categorias'] = Categoria.objects.all()
        context['categoria_id'] = self.kwargs['categoria_id']
        return context