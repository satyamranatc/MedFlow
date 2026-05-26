from django.urls import path

from . import views

urlpatterns = [
    path('getall/',views.getAll),
    path('getBy/<int:id>/',views.getById),
    path('adddoctor/',views.addDoctor),
    path('updatedoctor/<int:id>/',views.updateDoctor),
    path('deletedoctor/<int:id>/',views.deleteDoctor),
]
