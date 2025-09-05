from django.db import models
from django.contrib.auth.models import User

class News(models.Model):
    title = models.CharField("Название новости", max_length=200)
    summary = models.TextField("Краткое описание", max_length=300)
    content = models.TextField("Текст новости")
    created_at = models.DateTimeField("Дата и время", auto_now_add=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Автор")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Новость"
        verbose_name_plural = "Новости"
