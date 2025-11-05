from django.db import models
from django.urls import reverse

# Create your models here.


class Product(models.Model):
    SIZE_CHOICES = [
        ('XS', "Extra Small"),
        ('S', "Small"),
        ('M', "Medium"),
        ('L', "Large"),
        ('XL', "Extra Large"),
        ('XXL', "Double Extra Large"),
        ('F', "Free Size"),  
    ]

    TYPE_CHOICES = [
        ('kurti', "Women's Kurti"),
        ('saree', "Saree"),
        ('dress', "Western Dress"),
        ('shirt', "Men's Shirt"),
        ('tshirt', "Men's T-Shirt"),
        ('pant', "Men's Pant"),
        ('jean', "Jeans"),
        ('top', "Women's Top"),
        ('ethnic', "Ethnic Wear"),
        ('formal', "Formal Wear"),
        ('casual', "Casual Wear"),
        ('kids', "Kids Wear"),
        ('accessory', "Accessories"),
        ('footwear', "Footwear"),
        ('bag', "Handbags / Clutches"),
    ]

    title = models.CharField(max_length=300)
    thumbnail = models.ImageField(upload_to='products/thumbnails/')
    type = models.CharField(max_length=200, choices=TYPE_CHOICES)
    size = models.CharField(max_length=4, choices=SIZE_CHOICES)
    stock_qty = models.PositiveIntegerField()
    price = models.PositiveIntegerField()
    added_at = models.DateTimeField(auto_now_add=True)     

    def __str__(self):
        return f"Product: {self.title} sized : {self.size}"

    def get_absolute_url(self):
        return reverse("prod_detail", kwargs={"pk": self.pk})

class ProductImage(models.Model):
    img = models.ImageField(upload_to='products/images/')
    caption = models.CharField(max_length=200)
    product = models.ForeignKey(Product, related_name='images', on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Product: {self.product.title} image #{self.id}"
    

    def get_absolute_url(self):
        return reverse("prod_detail", kwargs={"pk": self.product.pk})