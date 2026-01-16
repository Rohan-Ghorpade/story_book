from django.shortcuts import render, redirect
from django.http import HttpResponse
from . models import collection,piece,book
from django.views import generic

from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required


# Create your views here.

# def index(request):
#     return HttpResponse("<h1>hello world</h1>")


@login_required
def index(request):
    all_collection = collection.objects.all()
    context = {
        "all_collection" : all_collection
    }
    return render(request,"myapp//myapptemplete.html",context)

@login_required
def books(request,slug):
    item = collection.objects.get(collection_name=slug)
    bitem = book.objects.filter(collection=item)
    context={
        "all_books":bitem
    }
    return render(request,"myapp//bookstemplate.html",context)



@login_required
def details(request,myapp_id):
    citems = book.objects.get(pk = myapp_id)
    pitem = piece.objects.filter(book=citems)
    context = {
        "all_pieces": pitem
    }
    return render(request,"myapp//piecetemplete.html",context)






def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('index')
        else:
            messages.error(request,"invalid username or password")

    return render (request, 'myapp//login.html')


def logout_view(request):
    logout(request)
    return redirect('login')



# # @login_required
# def home(request):
#     return render(request, 'myapp//home.html')