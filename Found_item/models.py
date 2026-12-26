from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Found_items(models.Model):
    CATEGORY_CHOICES=[
        ('Electronics','Electronics'),
        ('Books','Books'),
        ('Bags','Bags'),
        ('Clothes','Clothes'),
        ('Other','Other'),
    ]
    STATUS_CHOICES=[
            ('Found','Found'),
            ('Returned','Returned')
        ]
    user_id=models.ForeignKey(
            User,
            on_delete=models.SET_NULL,
            blank=True,
            null=True
    )
    item_name=models.CharField(null=False)
    desc=models.CharField()
    category=models.CharField(
        choices=CATEGORY_CHOICES,
        default="Electronics"
    )
    location_found=models.CharField()
    date_found=models.DateField()
    image=models.ImageField(upload_to='found_item/',blank=True,null=True)
    contact_details=models.CharField(null=False)
    status=models.CharField(
        choices=STATUS_CHOICES,
        default="Found"
    )


