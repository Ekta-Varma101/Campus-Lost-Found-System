from django.urls import path
from .import views

urlpatterns=[
    path('alllost_items/',views.alllost_items,name="alllost_items"),
    path('addlost_items/',views.addlost_items,name="addlost_items"),
    path('updatelost_items/<int:id>',views.updatelost_items,name="updatelost_items"),
    path('deletelost_items/<int:id>',views.deletelost_items,name="deletelost_items"),
]