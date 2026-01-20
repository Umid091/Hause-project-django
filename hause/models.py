
from django.db import models
from django.forms.fields import CharField


class House(models.Model):
    title=models.CharField(max_length=70)
    address=models.CharField(max_length=300)
    price=models.DecimalField(max_digits=12,decimal_places=2)
    rooms=models.PositiveIntegerField()
    description=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.title} |  {self.price}'

