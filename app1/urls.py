from django.urls import path
from . import views

urlpatterns = [
    path("", views.home),
    path("createaccount/", views.createaccount),
    path("createform", views.createform),
    path("accountdetails/", views.accountdetails),
    path("moneytransfer", views.moneytransfer),
    path("tranferfunc", views.tranferfunc),
    path("deposit", views.deposit),
    path("withdraw", views.withdraw), 
]
