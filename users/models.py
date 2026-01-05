from django.db import models


class Users(models.Model):
    class Role(models.Model):
        super_admin = 'SA', 'super-admin'
        admin = 'AD', 'admin'
        delivary = 'DEL', 'delivery'
        merchart = 'MER', 'merchart'
        client = "CL", 'client'
        
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    phone_number = models.IntegerField(max_length=15)
    role = models.CharField(max_length=255, choices=Role.choices)
    address = models.TextField(default=250)
    email = models.CharField(max_length=25)
    telegram_id = models.IntegerField(max_length=10)
    step = models.CharField(max_length=250)
    language = models.CharField(max_length=250)
