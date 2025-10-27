from django.db import models

class Products(models.Model):
    name = models.CharField(max_length=20)
    type = models.CharField(max_length=20)
    cost = models.DecimalField(decimal_places=2, max_digits=6)
    quantity = models.IntegerField(default=1)
    image = models.ImageField(upload_to='images/', blank=True, null=True, default='default.jpg')


    class Meta:
        verbose_name_plural = 'Product'

    def __str__(self):
        return f'{self.name}, {self.type}, {self.cost}, {self.quantity},{self.image}'

    @property
    def in_stock(self) -> bool:
        """Returns True if quantity > 0, else False"""
        return self.quantity > 0
