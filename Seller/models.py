from django.db import models
from Guest.models import *
from User.models import *
from Seller.models import *
from Admin.models import *
# Create your models here.
class tbl_product(models.Model):
    product_name = models.CharField(max_length=100)
    product_details = models.CharField(max_length=200)
    product_price = models.CharField(max_length=50)
    product_photo = models.FileField(upload_to='Assets/productdocs')
    product_status = models.IntegerField(default=0)
    subcategory = models.ForeignKey(tbl_subcategory, on_delete=models.CASCADE)
    model = models.ForeignKey(tbl_model, on_delete=models.CASCADE)
    seller = models.ForeignKey(tbl_seller, on_delete=models.CASCADE)

class tbl_gallery(models.Model):
    gallery_photo = models.FileField(upload_to='Assets/gallerydocs')
    product = models.ForeignKey(tbl_product, on_delete=models.CASCADE)

class tbl_stock(models.Model):
    stock_count = models.IntegerField()
    stock_date = models.DateField(auto_now_add=True)
    product = models.ForeignKey(tbl_product, on_delete=models.CASCADE)

class tbl_sellerservice(models.Model):
    sellerservice_amount = models.CharField(max_length=50)
    seller = models.ForeignKey(tbl_seller, on_delete=models.CASCADE)
    service = models.ForeignKey(tbl_service, on_delete=models.CASCADE)