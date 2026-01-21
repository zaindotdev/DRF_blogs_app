from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('blogposts/', views.blogpost_list, name='blogpost_list'),
    path('blogposts/<int:pk>/', views.blogpost_detail, name='blogpost_detail'),
]