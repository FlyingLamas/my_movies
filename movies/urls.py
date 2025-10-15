from django.urls import path
from . import views

urlpatterns = [
    path("", views.my_movies, name = "my-movies-name"),
    path("<slug:slug>", views.movie_detail, name = "movie-detail-name")
]


