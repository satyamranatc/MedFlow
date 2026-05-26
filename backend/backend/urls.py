from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('doctor/', include("Doctor.urls")),
    path('patents/', include("Patents.urls")),
    path('admin/', admin.site.urls),
]
