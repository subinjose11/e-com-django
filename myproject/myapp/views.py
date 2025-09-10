from math import e
from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import MovieInfo
from .form import MovieInfoForm

# Create your views here.
def create_movie(request):
    form = MovieInfoForm()
    # if request.method == 'POST':
    #     title = request.POST['title']
    #     description = request.POST['description']
    #     year = request.POST['year']
    #     movie = MovieInfo(title=title, description=description, year=year)
    #     movie.save()
    if request.method == 'POST':
        form = MovieInfoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list_movie')
        else:
            form = MovieInfoForm()

    return render(request, 'create.html', {'form': form})

def edit_movie(request, pk):
    movie = MovieInfo.objects.get(id=pk)
    if request.method == 'POST':
        form = MovieInfoForm(request.POST, instance=movie)
        if form.is_valid():
            form.save()
            return redirect('list_movie')
    else:
        form = MovieInfoForm(instance=movie)
        
    return render(request, 'edit.html', {'form': form})
  
def delete_movie(request, pk):
    movie = MovieInfo.objects.get(id=pk)
    movie.delete()
    movie_list = MovieInfo.objects.all()
    return render(request, 'list.html', {'movie_list': movie_list})
  

def list_movie(request):
    movie_list = MovieInfo.objects.all()
    return render(request, 'list.html', {'movie_list': movie_list})