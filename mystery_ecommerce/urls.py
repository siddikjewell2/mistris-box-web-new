from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('boxes.urls')),
    path('wholesale/', include('wholesale.urls')),
]

# Debug Toolbar - শুধু ডেভেলপমেন্ট এ
if settings.DEBUG:
    import debug_toolbar
    urlpatterns = [
        path('__debug__/', include(debug_toolbar.urls)),
    ] + urlpatterns

# মিডিয়া ফাইল সার্ভ করার জন্য (ছবি দেখানোর জন্য গুরুত্বপূর্ণ!)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)