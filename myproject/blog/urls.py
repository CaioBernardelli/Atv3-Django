from django.urls import path
from . import views

urlpatterns = [
    path("welcome",views.welcome, name = "welcome"),
    path("eco/<str:texto>/",views.eco, name = "eco"),
    path("info",views.info, name = "info"),
    path("home",views.home, name = "blog_home"),
    path("mult/<str:num>/",views.mult, name = "mult"),
    path("contato/<str:phone>", views.contato, name="blog_contato"),
    path("about", views.about, name="blog_about")

]