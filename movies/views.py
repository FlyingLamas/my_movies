from django.shortcuts import render
from .models import Movie

# Create your views here.

def my_movies(request):
    all_movies = Movie.objects.all()
    return render(request, "movies/index.html", {
        "all_movies": all_movies,
    })

def movie_detail(request, slug):
    movie = Movie.objects.get(slug = slug)
    return render(request, "movies/movie_detail.html", {
        "movie": movie,
    })


