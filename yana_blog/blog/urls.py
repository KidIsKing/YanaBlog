from django.urls import path

from . import views


app_name = 'blog'

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('post/<int:pk>/', views.post_id, name='post_id'),
    path(
        'category/<slug:category_slug>/',
        views.category_id,
        name='category_id'
    ),
]
