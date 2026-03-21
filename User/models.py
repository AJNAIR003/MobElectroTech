from django.db import models
from Guest.models import *
from User.models import *
from Seller.models import *
from Admin.models import *
# Create your models here.
class tbl_complaint(models.Model):
    complaint_title=models.CharField(max_length=50)
    complaint_content=models.CharField(max_length=50)
    Complaint_date=models.DateField(auto_now_add=True)
    complaint_reply=models.CharField(max_length=50,null=True)
    complaint_status=models.IntegerField(default=0)
    userid=models.ForeignKey(tbl_user,on_delete=models.CASCADE)
    sellerid=models.ForeignKey(tbl_seller,on_delete=models.CASCADE)


class tbl_booking(models.Model):
    booking_date=models.DateField(auto_now_add=True)
    booking_status=models.IntegerField(default=0)
    booking_amount=models.CharField(max_length=50)
    userid=models.ForeignKey(tbl_user,on_delete=models.CASCADE)

class tbl_cart(models.Model):
    cart_quantity=models.IntegerField(default=1)
    cart_status=models.IntegerField(default=0)
    product=models.ForeignKey(tbl_product,on_delete=models.CASCADE)
    booking=models.ForeignKey(tbl_booking,on_delete=models.CASCADE)

class tbl_servicebooking(models.Model):
    servicebooking_date=models.DateField(auto_now_add=True)
    servicebooking_status=models.IntegerField(default=0)
    servicebooking_amount=models.CharField(max_length=50,null=True)
    userid=models.ForeignKey(tbl_user,on_delete=models.CASCADE)
    sellerservice=models.ForeignKey(tbl_sellerservice,on_delete=models.CASCADE)
    product=models.ForeignKey(tbl_product,on_delete=models.CASCADE)

class tbl_rating(models.Model):
    rating_datetime=models.DateTimeField(auto_now_add=True)
    rating_content=models.CharField(max_length=50)
    rating_value=models.IntegerField(default=0)
    product=models.ForeignKey(tbl_product,on_delete=models.CASCADE,null=True)
    user=models.ForeignKey(tbl_user,on_delete=models.CASCADE)  

class tbl_externalservice(models.Model):
    externalservice_date = models.DateField(auto_now_add=True)
    product_name = models.CharField(max_length=100)
    product_brand = models.CharField(max_length=100)
    problem_description = models.TextField()
    product_image = models.FileField(upload_to='ExternalService/')
    service_status = models.IntegerField(default=0)
    service_amount = models.CharField(max_length=50,null=True)
    userid = models.ForeignKey(tbl_user,on_delete=models.CASCADE)
    sellerid = models.ForeignKey(tbl_seller,on_delete=models.CASCADE)