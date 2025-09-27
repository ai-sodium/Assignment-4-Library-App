from django.urls import path
from . import views
app_name = "library"
urlpatterns = [
    path("", views.home, name="home"),
    path("books/", views.book_list, name="book_list"),
    path("categories/", views.category_list, name="category_list"),
]
