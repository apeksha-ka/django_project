from django.db import models

class Course(models.Model):
    title = models.CharField(max_length=200)
    duration = models.CharField(max_length=100)
    fee = models.IntegerField()

    def __str__(self):

        return f"{self.title} {self.duration} {self.fee}"