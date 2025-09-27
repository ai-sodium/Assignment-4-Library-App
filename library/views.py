from django.shortcuts import render
from .models import Book, Category

def home(request):
    return render(request, "library/home.html")

def book_list(request):
    books = Book.objects.all()
    return render(request, "library/book_list.html", {"books": books})

def category_list(request):
    categories = Category.objects.all()
    return render(request, "library/category_list.html", {"categories": categories})
