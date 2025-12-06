from django import forms
from .models import Post, Comment

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['titulo', 'conteudo']

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['autor', 'texto']
        labels = {
            'autor' : 'Usuário',
            'texto' : 'Comentário',
        }