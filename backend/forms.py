from django import forms
from .models import Post, Comment, Categoria

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['titulo', 'conteudo', 'categorias']

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['autor', 'texto']
        labels = {
            'autor' : 'Usuário',
            'texto' : 'Comentário',
        }
class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nome', 'descricao']