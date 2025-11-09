from django.urls import path
from .views import articleView

urlpatterns = [
    path('', articleView.as_view(), name='article_list'),
    path('<int:post_id>/', articleView.as_view(), name='article_detail'),
]