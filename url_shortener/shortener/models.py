from django.db import models
from django.db.models.functions import Now

# Create your models here.
class URLAddress(models.Model):
    id = models.AutoField(primary_key=True)
    url = models.URLField(max_length=255, unique=True)
    shortCode = models.CharField(max_length=30)
    createdAt = models.DateTimeField(db_default=Now())
    updatedAt = models.DateTimeField(db_default=Now())


    def __str__(self):
        return f'{self.shortCode} : {self.url}'