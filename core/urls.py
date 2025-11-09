from django.contrib import admin
from django.urls import path, include
from .views import HomeView
from .settings import DEBUG

urlpatterns = [
        path('', HomeView.as_view(), name='home'),
        path('article/', include('article.urls')),
        path('exam/', include('exam.urls')),
        path('admin/', admin.site.urls),
        path('auth/', include('authentication.urls')),
        path('us/', include('contactUs.urls')),
    ]

if DEBUG:
    from django.conf import settings
    from django.conf.urls.static import static
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
