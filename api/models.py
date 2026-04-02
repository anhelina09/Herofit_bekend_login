from django.db import models

class Workout(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()

    def __str__(self):
        return self.title


class Exercise(models.Model):
    workout = models.ForeignKey(Workout, on_delete=models.CASCADE, related_name='exercises')
    name = models.CharField(max_length=255)
    reps = models.IntegerField()
    sets = models.IntegerField()

    def __str__(self):
        return self.name