from django.shortcuts import render

#python3 manage.py runserver
# Create your views here.
def starting_page(request):
    return render(request,"blog/index.html") 

def posts(request):
    pass 

def post_detail(request):
    pass


    