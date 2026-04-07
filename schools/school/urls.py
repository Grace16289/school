from django.urls import path
from school import views

urlpatterns=[
    path('', views.index,name="index"),
    path('addrecords/', views.addrecords,name="addrecords"),
    path('display', views.displayrecords,name="displayrecords"),
    ]
