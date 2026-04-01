from django.db import models
from django.db.models.signals import post_migrate
from django.dispatch import receiver

class Product(models.Model):
    product_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=200)
    description = models.TextField()
    
    def __str__(self):
        return self.name
    
    class Meta:
        db_table = 'products'

# Auto-create sample products after migration
@receiver(post_migrate)
def create_sample_products(sender, **kwargs):
    if sender.name == 'core' and Product.objects.count() == 0:
        products = [
            ('Laptop', 'High-performance laptop with 16GB RAM, 512GB SSD'),
            ('Smartphone', 'Latest 5G smartphone with amazing camera'),
            ('Wireless Headphones', 'Noise-cancelling with 30hr battery life'),
            ('Mechanical Keyboard', 'RGB backlight, programmable keys'),
            ('Gaming Mouse', 'High-precision, 16000 DPI sensor'),
            ('4K Monitor', '27-inch UHD, HDR support, 144Hz'),
        ]
        for name, desc in products:
            Product.objects.create(name=name, description=desc)
        print("✓ Sample products created")