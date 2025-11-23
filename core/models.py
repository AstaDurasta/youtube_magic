from django.db import models

class Video(models.Model):
    header = models.CharField(max_length=50)
    text = models.TextField()
    link = models.URLField()

