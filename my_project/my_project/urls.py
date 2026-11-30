from django.urls import path, include
from django.contrib import admin

urlpatterns = [
    path('api/', include("my_site.urls")),
    path('admin/', admin.site.urls),
]
