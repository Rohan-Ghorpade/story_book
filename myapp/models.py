from django.db import models

# Create your models here.
class collection(models.Model):
    collection_name = models.SlugField(unique=True,max_length=100)
    description = models.CharField(max_length=500)
    collcover=models.CharField(max_length=10000)

    def __str__(self):
        return self.collection_name


class book(models.Model):
    collection = models.ForeignKey(collection, on_delete=models.CASCADE)
    books_img = models.CharField(max_length=200)
    title = models.CharField(max_length=200)
    year = models.IntegerField()
    Aritist = models.CharField(max_length = 200)

    def __str__(self):
        return self.title

class piece(models.Model):
    book=models.ForeignKey(book, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    type = models.CharField(max_length=200)
    Aritist = models.CharField(max_length=200)
    year = models.IntegerField()
    piececover = models.CharField(max_length=1000)
    details = models.CharField()

    def __str__(self):
        return self.title



