import logging
from django.shortcuts import render,HttpResponse
from django.http import HttpResponse
from .models import post
# Create your views here.

app_name='blog'
# content=[
#         {"id":1,"title":"post 1","text":"content para 1","img":"https://picsum.photos/400/250?random=4"},
#         {"id":2,"title":"post 2","text":"content para 2","img":"https://th.bing.com/th/id/OIP.neUHCirum9horGt4aQUHdwHaEK?w=311&h=180&c=7&r=0&o=7&cb=ucfimg2&pid=1.7&rm=3&ucfimg=1"},    
#         {"id":3,"title":"post 3","text":"content para 3","img":"https://picsum.photos/400/250?random=1"},   
#         {"id":4,"title":"post 4","text":"content para 4","img":"https://picsum.photos/400/250?random=2"},
#         {"id":5,"title":"post 5","text":"content para 5","img":"https://picsum.photos/400/250?random=3"},
#         {"id":6,"title":"post 6","text":"content para 6","img":"https://picsum.photos/400/250?random=5"},    
#         {"id":7,"title":"post 7","text":"content para 7","img":"https://picsum.photos/400/250?random=6"},   
#         {"id":8,"title":"post 8","text":"content para 8","img":"https://picsum.photos/400/250?random=7"}
# ]
def index(request):
    posts=post.objects.all()
    return render(request, "blog/index.html",{'contents':posts})

def blog(request):
    posts=post.objects.all()
    return render(request,"blog/blogs.html",{'contents':posts})

def about(request):
    return render(request,"blog/about.html")

def contact(request):
    return render(request,"blog/contact.html")

def details(request,id):
    posts=post.objects.all()
    # static data
    # pp=next((item for item in posts if item["id"]==id),None)
    # log=logging.getLogger("Tesing")
    # log.debug(f"post variable is {pp}")
    
    # db data
    posts=post.objects.get(pk=id)
    
    return render(request,"blog/detailed.html",{'con':posts})


