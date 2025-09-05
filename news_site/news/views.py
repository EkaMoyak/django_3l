from django.shortcuts import render
from .models import News

def index(request):
    return render(request, 'news/index.html')

def news_list(request):
    news_list = News.objects.all().order_by('-created_at')  # новые сверху
    return render(request, 'news/news_list.html', {'news_list': news_list})