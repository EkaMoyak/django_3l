from django.urls import path
from . import views

app_name = 'news'

urlpatterns = [
    path('', views.index, name='index'),           # Главная страница
    path('news/', views.news_list, name='news_list'),  # Страница новостей
]