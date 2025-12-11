from django.db import models
from django.conf import settings


# Create your models here.. this is just an example
class Place(models.Model):
    name = models.CharField(max_length=255, db_index=True)

    def __str__(self):
        return self.name