from django.urls import path
from . import views


urlpatterns = [
    path("",views.index,name="index-page"),
    path("blogs/",views.blog,name="blog-page"),
    path("about",views.about,name="about-page"),
    path("contact",views.contact,name="contact-page"),
    path("details/<int:id>",views.details,name="detailed"),
]
