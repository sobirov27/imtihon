from django.db import models
from users.models import Users
# Create your models here.

class Delivery(models.Model):
    user = models.ForeignKey(Users, on_delete=models.CASCADE)
    wallet = models.IntegerField(max_length=250)
    order_count = models.IntegerField(max_length=250)
    working_status = models.BooleanField(default=True)




class Delivery_workdays(models.Model):
    delivery_id = models.ForeignKey(Delivery, on_delete=models.CASCADE)
    work_time = models.DateField()
    week_days = models.ManyToManyField()
    


class Week_days(models.Model):
    name = models.CharField(max_length=100)

class Ask(models.Model):
    class Status(models.TextChoices):
        CASH = 'cash', 'cash'
        CART = 'cart', 'cart'
        BOTH = 'both', 'both'

    question_text = models.CharField(max_length=200)
    status = models.CharField(
        max_length=2,
        choices=Status.choices,
    )

class Delivery_wallet_log(models.Model):
    delivery = models.ForeignKey(Delivery, on_delete=models.CASCADE)
    user = models.ForeignKey(Delivery, on_delete=models.CASCADE)
    amount_cash = models.IntegerField(max_length=250)
    amount_cart = models.IntegerField(max_length=250)
    type = models.ForeignKey(Ask, on_delete=models.CASCADE)
    is_take = models.BooleanField()
    created_at = models.DateTimeField()


class Delivery_group(models.Model):
    delivery = models.ForeignKey(Delivery, on_delete=models.CASCADE)
    group_id = models.CharField()
    group_name = models.TextField(max_length=50)

class Felivery_group_topic(models.Model):
    delivery_group = models.ForeignKey(Delivery, on_delete=models.CASCADE)
    topic_name = models.CharField(max_length=250)
    message_id = models.CharField()
    topic_id = models.CharField()


class Delivery_addresses(models.Model):
    delivery = models.ForeignKey(Delivery, on_delete=models.CASCADE)
    address_name = models.TextField(max_length=250)
    langitude = models.CharField(max_length=250)
    latitude = models.CharField(max_length=250)
    created_at = models.DateField()

