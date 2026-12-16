from django.shortcuts import render
from datetime import date 
#python3 manage.py runserver
# Create your views here.
all_posts = [
    {
        "slug":"hike-in-the-mountains",
        "image":"mountains.jpg",
        "author":"Maximilian",
        "date":date(2026,1,26),
        "title":"Mountain Hiking",
        "excerpt": "There is nothing like views you get when hiking in mountains! and i wasn't even prepared for what happened whilst I was enjoying the view",
        "content": """
        Lorem ipsum dolor sit amet consectetur adipisicing elit. Ullam nesciunt blanditiis laborum 
        laudantium aperiam quae iure! Error, 
        autem unde non quam quod excepturi commodi facilis maiores, nesciunt debitis ullam ipsam!
        
        Lorem ipsum dolor sit amet consectetur adipisicing elit. Ullam nesciunt blanditiis laborum 
        laudantium aperiam quae iure! Error, 
        autem unde non quam quod excepturi commodi facilis maiores, nesciunt debitis ullam ipsam!
        
        Lorem ipsum dolor sit amet consectetur adipisicing elit. Ullam nesciunt blanditiis laborum 
        laudantium aperiam quae iure! Error, 
        autem unde non quam quod excepturi commodi facilis maiores, nesciunt debitis ullam ipsam!
        """
    },
    {
        "slug":"Mountains",
        "image":"mountains.jpg",
        "author":"Maximilian",
        "date":date(2026,2,26),
        "title":"Mountain Hiking",
        "excerpt": "There is nothing like views you get when hiking in mountains! and i wasn't even prepared for what happened whilst I was enjoying the view",
        "content": """
        Lorem ipsum dolor sit amet consectetur adipisicing elit. Ullam nesciunt blanditiis laborum 
        laudantium aperiam quae iure! Error, 
        autem unde non quam quod excepturi commodi facilis maiores, nesciunt debitis ullam ipsam!
        
        Lorem ipsum dolor sit amet consectetur adipisicing elit. Ullam nesciunt blanditiis laborum 
        laudantium aperiam quae iure! Error, 
        autem unde non quam quod excepturi commodi facilis maiores, nesciunt debitis ullam ipsam!
        
        Lorem ipsum dolor sit amet consectetur adipisicing elit. Ullam nesciunt blanditiis laborum 
        laudantium aperiam quae iure! Error, 
        autem unde non quam quod excepturi commodi facilis maiores, nesciunt debitis ullam ipsam!
        """
    },
    {
        "slug":"hike-in-the-mountains2",
        "image":"mountains.jpg",
        "author":"Maximilian",
        "date":date(2026,6,26),
        "title":"Mountain Hiking",
        "excerpt": "There is nothing like views you get when hiking in mountains! and i wasn't even prepared for what happened whilst I was enjoying the view",
        "content": """
        Lorem ipsum dolor sit amet consectetur adipisicing elit. Ullam nesciunt blanditiis laborum 
        laudantium aperiam quae iure! Error, 
        autem unde non quam quod excepturi commodi facilis maiores, nesciunt debitis ullam ipsam!
        
        Lorem ipsum dolor sit amet consectetur adipisicing elit. Ullam nesciunt blanditiis laborum 
        laudantium aperiam quae iure! Error, 
        autem unde non quam quod excepturi commodi facilis maiores, nesciunt debitis ullam ipsam!
        
        Lorem ipsum dolor sit amet consectetur adipisicing elit. Ullam nesciunt blanditiis laborum 
        laudantium aperiam quae iure! Error, 
        autem unde non quam quod excepturi commodi facilis maiores, nesciunt debitis ullam ipsam!
        """
    }
]
def get_date(post):
    return post['date']

def starting_page(request):
    sorted_posts = sorted(all_posts,key=get_date)
    latest_posts = sorted_posts[-3:]
    return render(request,"blog/index.html",{
       "posts":latest_posts 
    }) 

def posts(request):
    return render(request,"blog/all-posts.html",{
        "all-posts":all_posts
    })

def post_detail(request,slug):
    identified_post = next(post for post in all_posts if post['slug'] == slug)
    return render(request,"blog/post-detail.html",{
        "post": identified_post
    })


    