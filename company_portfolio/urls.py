from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.core.urls')),
    path('accounts/', include('apps.accounts.urls')),
    path('blog/', include('apps.blog.urls')),
    path('careers/', include('apps.careers.urls')),
    path('portfolio/', include('apps.portfolio.urls')),
    path('404/', TemplateView.as_view(template_name='errors/404.html'), name='404'),
    path('500/', TemplateView.as_view(template_name='errors/500.html'), name='500'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
