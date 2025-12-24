from django.db import models

# Create your models here.
class Students(models.Model):
    Student_id = models.AutoField(primary_key=True)
    Name = models.CharField(max_length=100)
    Email = models.EmailField(max_length=254, unique=True)
    Age = models.IntegerField()
    Address = models.CharField(max_length=255)

    def __str__(self):
        return self.Name