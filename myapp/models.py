from django.db import models

# Create your models here.

class Items(models.Model):
    name = models.CharField(max_length=100)
    description =  models.CharField(max_length=100)
    price = models.FloatField()
    available_stock = models.IntegerField()
    def __str__(self):
        return self.title
    
class BlogModel(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    content = models.TextField()
    date_of_post = models.DateField(auto_now_add=True)
    last_updated = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.title