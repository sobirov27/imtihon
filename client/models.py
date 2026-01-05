from django.db import models
from users.models import Users
# Create your models here.


class Client(models.Model):
    user = models.ForeignKey(Users, on_delete=models.CASCADE)
    order_count = models
    return_products_count = models
    tags = models.ManyToManyField()
    lead_id = models.CharField(max_length=250)
    lead_status_id = models.ForeignKey(Users, on_delete=models.CASCADE)
    trek_number = models.IntegerField(max_length=250)
    custom_number = models
    from_where = models


class Tags(models.Model):
    name = models.TextField(max_length=250)


class Lead_status(models.Model):
    name = models.TextField(max_length=250)
    status_id = models.CharField(max_length=250)    



class Favorites(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    product_id = models.ForeignKey(Client, on_delete=models.CASCADE)


class Cart(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    product_id = models.ForeignKey(Client, on_delete=models.CASCADE)
    quantity = models.IntegerField(max_length=250)
    price = models.IntegerField(max_length=250)
