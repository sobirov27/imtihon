from django.db import models
from users.models import Users

# Create your models here.

class Fargo(models.Model):
    name = models.CharField(max_length=250)
    fargo_id = models.CharField(max_length=250)
    fargo_status = models.TextField(max_length=250)


class Order(models.Model):
    client = models.ForeignKey()
    delivery = models.ForeignKey()
    adddress = models.TextField(max_length=250)
    total_price = models.IntegerField(max_length=250)
    status = models.IntegerField()
    payment_type = models.IntegerField()
    is_sent_fargo = models.IntegerField()
    fargo = models.ForeignKey(Fargo, on_delete=models.CASCADE)
