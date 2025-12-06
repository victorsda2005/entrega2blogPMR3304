from django.urls import path

from . import views

app_name = 'backend'
urlpatterns = [
    path('', views.PostListView.as_view(), name='index'),
    path('search/', views.PostSearchView.as_view(), name='search'),
    path('<int:post_id>/', views.PostDetailView.as_view(), name='detail'),
    path('create/', views.PostCreateView.as_view(), name='create'),
    path('update/<int:post_id>/', views.PostUpdateView.as_view(), name='update'),
    path('delete/<int:post_id>/', views.PostDeleteView.as_view(), name='delete'),
    path('<int:post_id>/comment/', views.add_comment, name='comment'),
    path('categorias/', views.CategoriaListView.as_view(), name='categoria_list'),
    path('categoria/<int:categoria_id>/', views.CategoriaDetailView.as_view(), name='categoria_detail'),
]