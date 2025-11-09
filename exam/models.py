from django.db import models
from django.utils.crypto import get_random_string
from article.models import Article
from django.contrib.auth.models import User

class ExamManager(models.Manager):

    def create(self, **kwargs):
        
        kwargs['tested_count'] = 0
      
        kwargs['passed_count'] = 0
        
        # Generate a unique slug for the exam
        kwargs['slug'] = str(kwargs["exam_number"])+get_random_string(length=7, allowed_chars="123456789")

        return super().create(**kwargs)
    

class Exam(models.Model):

    exam_number = models.IntegerField(verbose_name='شماره آزمون',unique=True)
    tested_count = models.IntegerField(default=0, verbose_name='تعداد آزمون داده شده')
    passed_count = models.IntegerField(default=0, verbose_name='تعداد آزمون قبول شده')

    slug = models.SlugField(max_length=100, 
                            verbose_name='اسلاگ', 
                            null=False, 
                            editable=False
    )

    def __str__(self):

        return str(self.exam_number)
    
    objects = ExamManager()


class Question(models.Model):
    # check if the correct_option is set and the corresponding option is filled
    # if not, raise a ValueError
    def save(self, *arg, **kwargs):
        match self.correct_option:
            case "1":
                if not self.option_1:
                    raise ValueError("گزینه ۱ باید پر شود")
            case "2":
                if not self.option_2:
                    raise ValueError("گزینه ۲ باید پر شود")
            case "3":
                if not self.option_3:
                    raise ValueError("گزینه ۳ باید پر شود")
            case "4":
                if not self.option_4:
                    raise ValueError("گزینه ۴ باید پر شود")
        
        return super().save(*arg, **kwargs)
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='questions')
    text = models.TextField(verbose_name='متن سوال')

    image = models.ImageField(upload_to='questions/', null=True, blank=True, verbose_name='تصویر سوال')
    related_article = models.ForeignKey(Article, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='مقاله مرتبط')
    option_1 = models.CharField(max_length=255, verbose_name='گزینه ۱',null=True,blank=True)
    option_2 = models.CharField(max_length=255, verbose_name='گزینه ۲',null=True,blank=True)
    option_3 = models.CharField(max_length=255, verbose_name='گزینه ۳',null=True,blank=True)
    option_4 = models.CharField(max_length=255, verbose_name='گزینه ۴',null=True,blank=True)

    Options = {
        '1': "گزینه 1",
        '2': "گزینه 2",
        '3': "گزینه 3",
        '4': "گزینه 4"
    }
    correct_option = models.CharField(max_length=1, choices=Options,
        blank=False
    )

    def __str__(self):
        return f"سوال از آزمون {self.exam.exam_number}"
    

class UserResault(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='exam_resaults',verbose_name="کاربر")
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='user_resaults',verbose_name="آزمون")
    wrong_count = models.IntegerField(verbose_name='تعداد اشتباهات', default=0)
    passed = models.BooleanField(default=False, verbose_name='قبول شده')

    def __str__(self):
        return f"{self.user.username} - {self.exam.exam_number} - {'قبول' if self.passed else 'رد شده'}"
    