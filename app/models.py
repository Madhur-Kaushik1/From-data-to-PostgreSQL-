from django.db import models

class data(models.Model):
    user_name = models.CharField(max_length=20)
    password = models.CharField(max_length=50)

    def __str__(self):
        return self.user_name