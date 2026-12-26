from django.urls import path
from .import views

urlpatterns=[
    path('allfound_items/',views.allfound_items,name="allfound_items"),
    path('addfound_items/',views.addfound_items,name="addfound_items"),
    path('updatefound_items/<int:id>',views.updatefound_items,name="updatefound_items"),
    path('deletefound_items/<int:id>',views.deletefound_items,name="deletefound_items"),
]