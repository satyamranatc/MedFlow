from django.urls import path

from . import views

urlpatterns = [
    path('getall/',views.getAll),
    path('getBy/<int:id>/',views.getById),
    path('Patents/',views.Patents),
    path('updatePatents/<int:id>/',views.updatePatents),
    path('deletePatents/<int:id>/',views.deletePatents),
]
