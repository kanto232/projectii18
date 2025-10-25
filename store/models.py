from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator
from phonenumber_field.modelfields import PhoneNumberField


class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(15), MaxValueValidator(70)], null=True, blank=True)
    date_registered = models.DateTimeField(auto_now_add=True)  # ← добавь это

    phone_number = PhoneNumberField(null=True, blank=True)
    STATUS_CHOICES = (
        ('gold', 'gold'),
        ('silver', 'silver'),
        ('bronze', 'bronze'),
        ('simple', 'simple'),
    )
    status = models.CharField(max_length=32, choices=STATUS_CHOICES, default='simple')
    data_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.username}-{self.last_name}'

class Category(models.Model):
    category_name = models.CharField(max_length=50, unique=True)
    category_image = models.ImageField(upload_to='category_image/', null=True, blank=True)

    def __str__(self):
        return self.category_name

class SubCategory(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='subcategory')
    subcategory_name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.subcategory_name

class Product(models.Model):
    product_name = models.CharField(max_length=64)
    price = models.PositiveSmallIntegerField()
    subcategory = models.ForeignKey(SubCategory, on_delete=models.CASCADE, related_name='subcategory_products')
    article_number = models.PositiveSmallIntegerField(unique=True)
    description = models.TextField()
    video = models.FileField(upload_to='product_video/', null=True, blank=True)
    product_type = models.BooleanField(default=False)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.product_name}, {self.price}'

    def get_avg_rating(self):
        rating = self.comments.all()
        if rating.exists():
            return sum([i.stars for i in rating]) / rating.count()
        return 0

    def count_person(self):
        rating = self.comments.all()
        return rating.count()

class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images_product')
    image = models.ImageField(upload_to='product_image/')

class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='reviews')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='review_product')
    comment = models.TextField(null=True, blank=True)
    stars = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 6)], null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.stars}'

class Cart(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.user}'

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveSmallIntegerField(default=1)

    def __str__(self):
        return f'{self.quantity}, {self.product}'