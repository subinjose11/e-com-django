from django.db import models


class CensorInfo(models.Model):
    rating = models.CharField(max_length=10)
    cerified_by = models.CharField(max_length=100,null=True)

    def __str__(self):
        return self.rating
class DirectorInfo(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class ActorInfo(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

   
# Create your models here.
class MovieInfo(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    year = models.IntegerField()
    censor_details = models.OneToOneField(CensorInfo, on_delete=models.SET_NULL,related_name='movie',null=True)
    directed_by = models.ForeignKey(DirectorInfo, on_delete=models.CASCADE,related_name='directed_movie',null=True)
    actors = models.ManyToManyField(ActorInfo,related_name='acted_movies')
    def __str__(self):
        return self.title
   

    