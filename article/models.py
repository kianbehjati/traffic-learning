from django.db import models
from django_jalali.db import models as jmodels

class ArticleManager(models.Manager):
    def create(self, **kwargs):
        if kwargs['views'] is None or kwargs['views'] != 0:
            kwargs['views'] = 0
        return super().create(**kwargs)
    
class Article(models.Model):
    
    title = models.CharField(max_length=200, verbose_name='عنوان مقاله', blank=False)
    image = models.ImageField(upload_to='blog_images/', verbose_name='تصویر مقاله', blank=False)
    views = models.IntegerField(default=0,blank=False, verbose_name='تعداد بازدید')
    
    content = models.TextField(blank=False, verbose_name='محتوای مقاله')

    created_at = jmodels.jDateField(auto_now_add=True, verbose_name='تاریخ ایجاد')

    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return f"/article/{self.id}/"
    
    objects = ArticleManager()
