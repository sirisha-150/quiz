from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User  

class Member(models.Model):
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    email = models.EmailField(max_length=255)
    password = models.CharField(max_length=150)

    def __str__(self):
        return f"{self.firstname} {self.lastname}"


class myUser(models.Model):
    firstname = models.CharField(max_length=30)
    lastname = models.CharField(max_length=30)
    email = models.EmailField(max_length=30)
    password = models.CharField(max_length=30)
    panel = models.CharField(
    max_length=10,
    choices=[("admin", "Admin"), ("user", "User")],
    default="user"
)

       
    def __str__(self):
        return f"{self.email} ({self.panel})"
    
   

class OTP(models.Model):
    user = models.ForeignKey(myUser, on_delete=models.CASCADE)
    code = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    is_used = models.BooleanField(default=False)

    def is_expired(self):
        return timezone.now() > self.expires_at
    

# ✅ FIXED: Capitalized Product model
class Product(models.Model):
    product = models.CharField(max_length=100)
    quality = models.CharField(max_length=50)
    quantity = models.IntegerField()
    # admin = models.ForeignKey(myUser, on_delete=models.CASCADE, related_name="products")
    admin_name = models.CharField(max_length=100, default="Admin")
   

    def __str__(self):
        return f"{self.product} ({self.quality})"


# ✅ FIXED: Product foreign key points to Product model, not User
class Order(models.Model):
    user = models.ForeignKey(myUser, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity_bought = models.PositiveIntegerField()
    purchase_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} ordered {self.quantity_bought} of {self.product}"


class Cart(models.Model):
    user = models.OneToOneField(myUser, on_delete=models.CASCADE)


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)  # ✅ FIXED
    quantity = models.PositiveIntegerField(default=1)


class Item(models.Model):
    productname = models.CharField(max_length=50)
    quality = models.CharField(max_length=50)
    quantity = models.PositiveIntegerField()

    def __str__(self):
        return self.productname
