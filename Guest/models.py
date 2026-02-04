from django.db import models
from Admin.models import *
from Guest.models import *

# Create your models here.

class tbl_user(models.Model):
    user_name=models.CharField(max_length=50)
    user_gender=models.CharField(max_length=50)
    user_contact=models.CharField(max_length=50)
    user_email=models.CharField(max_length=50)
    user_password=models.CharField(max_length=50)
    place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)
    user_address=models.CharField(max_length=50)
    user_file=models.FileField(upload_to='Assets/userDocs/')
    user_status=models.IntegerField(default=0)
    

class tbl_seller(models.Model):
    seller_name=models.CharField(max_length=50)
    seller_contact=models.CharField(max_length=50)
    seller_email=models.CharField(max_length=50)
    seller_password=models.CharField(max_length=50)
    place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)
    seller_date=models.CharField(max_length=50)
    seller_lisencenum=models.CharField(max_length=50)
    seller_ownername=models.CharField(max_length=50)
    seller_lisence=models.FileField(upload_to='Assets/sellerDocs/')
    seller_adharcard=models.FileField(upload_to='Assets/sellerDocs/')
    seller_status=models.IntegerField(default=0)

