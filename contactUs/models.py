from django.db import models
from django.core.validators import EmailValidator
class ContactUs(models.Model):
    name = models.CharField(max_length=100,verbose_name="نام")
    email = models.EmailField(verbose_name="ایمیل",validators=[EmailValidator])
    subject = models.CharField(max_length=200, verbose_name="موضوع")
    message = models.TextField(verbose_name="پیام")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ارسال")

    class Meta:
        verbose_name = "تماس با ما"
        verbose_name_plural = "تماس با ما"

    def __str__(self):
        return f"{self.name} - {self.subject}"
    
class AboutUs(models.Model):
    title = models.CharField(max_length=200,verbose_name="عنوان")
    content = models.TextField(verbose_name="محتوا")

    phonenumber = models.CharField(max_length=15, verbose_name="شماره تماس", blank=True, null=True)
    email = models.EmailField(verbose_name="ایمیل", validators=[EmailValidator], blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True,verbose_name="تاریخ ایجاد")

    class Meta:
        verbose_name = "درباره ما"
        verbose_name_plural = "درباره ما"
    def __str__(self):
        return self.title