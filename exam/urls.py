from django.urls import path
from .views import ExamView

urlpatterns = [
    path('<slug:slug>', ExamView.as_view(), name='exam_detail'),
    path('', ExamView.as_view(), name='exam_list'),
]