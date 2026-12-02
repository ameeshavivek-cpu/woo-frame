from django.db import models

class WooModel(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=100)
    email = models.EmailField()
    def __str__(self):
        return self.name
