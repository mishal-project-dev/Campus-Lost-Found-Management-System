# core/models.py
from django.db import models
from django.contrib.auth.models import User
class Item(models.Model):
    ITEM_TYPE = (
        ('lost', 'Lost'),
        ('found', 'Found'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='items/')
    contact = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    item_type = models.CharField(max_length=10, choices=ITEM_TYPE)

    claimed = models.BooleanField(default=False)   # ⭐ ADD THIS

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title