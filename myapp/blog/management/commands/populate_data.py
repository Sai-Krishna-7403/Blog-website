
from blog.models import post
from django.core.management.base import BaseCommand 


class Command(BaseCommand):
    help="This command use for inserting the post"
    
    def handle(self, *args, **options):
        title=[
            "My First Line of Code",
            "Why Learn Git & GitHub",
            "Django Explained Simply",
            "My Developer Daily Routine",
            "Staying Motivated in Coding",
            "Building My First Website",
            "Why Python Suits Beginners",
            "Minimalist Web Design Tips",
            "Staying Consistent in Tech",
            "Why You Should Start Blogging",
            "My Backend Dev Journey",
            "How I Organize Projects",
            "Take Breaks While Coding",
            "Tools I Use as a Developer",
            "Lessons from My First Django App",
            "How Side Projects Improve Skills",
            "My Time-Saving Python Tips",
            "How Books Improve Coding Skills",
            "Why Clean Code Matters",
            "Managing Stress While Learning",
            ]

        contents=[
            "A small moment that opened the door to endless possibilities.",
            "Version control is the backbone of modern development.",
            "A high-level framework that makes web development faster.",
            "Simple habits that keep me focused and productive.",
            "Techniques that make learning enjoyable and consistent.",
            "The excitement of bringing a web page to life.",
            "Easy to read, powerful, and perfect for beginners.",
            "Why simple designs often deliver the best user experience.",
            "Small daily progress builds mastery.",
            "Blogging improves thinking and communication.",
            "Exploring APIs, logic, and databases.",
            "Methods to keep codebases clean and manageable.",
            "Short breaks improve focus and reduce burnout.",
            "My go-to tools for coding efficiently.",
            "Understanding the full power of Django's workflow.",
            "Side projects strengthen creativity and skills.",
            "Handy shortcuts like list comprehensions and lambda.",
            "Books expand your technical and mental toolkit.",
            "Writing readable and maintainable code matters.",
            "Simple techniques for maintaining mental balance.",
            ]

        image_urls=[
             "https://picsum.photos/id/1/200/300",
             "https://picsum.photos/id/2/200/300",
             "https://picsum.photos/id/3/200/300",
             "https://picsum.photos/id/4/200/300",
             "https://picsum.photos/id/5/200/300",
             "https://picsum.photos/id/6/200/300",
             "https://picsum.photos/id/7/200/300",
             "https://picsum.photos/id/8/200/300",
             "https://picsum.photos/id/9/200/300",
             "https://picsum.photos/id/10/200/300",
             "https://picsum.photos/id/11/200/300",
             "https://picsum.photos/id/12/200/300",
             "https://picsum.photos/id/13/200/300",
             "https://picsum.photos/id/14/200/300",
             "https://picsum.photos/id/15/200/300",
             "https://picsum.photos/id/16/200/300",
             "https://picsum.photos/id/17/200/300",
             "https://picsum.photos/id/18/200/300",
             "https://picsum.photos/id/19/200/300",
             "https://picsum.photos/id/20/200/300",
            ]

        for title,content,image in zip(title,contents,image_urls):
            post.objects.create(title=title,content=content,image=image)
            
        self.stdout.write(self.style.SUCCESS("complete the insertion"))