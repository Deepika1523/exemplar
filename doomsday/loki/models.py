from django.db import models

class Loki(models.Model):
    title = models.TextField(max_length=100)
    content = models.TextField(max_length=1000)
   