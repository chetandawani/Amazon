from django.db import models
from django.utils import timezone

# Get the current time
current_time = timezone.now()
print(current_time)


class Contact(models.Model):
    # contact_id=models.AutoField(primary_key=True)
    name=models.CharField(max_length=50)
    email=models.EmailField()
    desc=models.TextField(max_length=500)
    phonenumber=models.IntegerField()

    def __str__(self):
        return self.name
    

    # Create your models here.
class Order(models.Model):
    order_id = models.CharField(max_length=150, default="5", unique=False)
    RazorPay_Payment_id = models.CharField(max_length=150)
    items_json =  models.CharField(max_length=5000,default="")
    name = models.CharField(max_length=90)
    amount = models.IntegerField(default=1)
    email = models.CharField(max_length=90)
    address1 = models.CharField(max_length=200,default="")
    address2 = models.CharField(max_length=200,default="")
    city = models.CharField(max_length=100,default="")
    state = models.CharField(max_length=100,default="")
    zip_code = models.CharField(max_length=100,default="")    
    amountpaid=models.CharField(max_length=500)
    paid=models.BooleanField(max_length=20,default="False")
    phone = models.CharField(max_length=100,default="")

    def __str__(self):
        return self.name
    
class OrderUpdate(models.Model):
    update_id= models.AutoField(primary_key=True)
    order_id = models.IntegerField(default="")
    update_desc = models.CharField(max_length=1000)
    delivered = models.BooleanField(default=False)
    timestamp = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return self.update_desc[0:7] + "...."

class Product(models.Model):
    product_id = models.AutoField
    product_name = models.CharField(max_length=100)
    category = models.CharField(max_length=100, default="")
    subcategory = models.CharField(max_length=50, default="")
    price = models.IntegerField(default=0)
    desc = models.CharField(max_length=400)
    image = models.ImageField(upload_to='images/images')
    
    def __str__(self):
        return self.product_name
