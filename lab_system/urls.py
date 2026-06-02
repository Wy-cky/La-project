from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),           # Login, Dashboard, etc.
    path('units/', include('units.urls')),
    path('labs/', include('labs.urls')),
    path('submissions/', include('submissions.urls')),
    path('grading/', include('grading.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)