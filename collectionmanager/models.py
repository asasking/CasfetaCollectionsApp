from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()
COLLECTION_LEVELS = [
    ('district', 'DISTRICT'),
    ('region', 'REGION'),
    ('national', 'NATIONAL')
]

COLLECTION_TYPES = [
    ('custom', 'CUSTOM'),
    ('15%', '15PERCENT'),
    ('certificate', 'CERTIFICATE'),
    ('other', 'OTHER')
]
from core.models import Region, District, CasfetaBranch

class Collection(models.Model):

    name = models.CharField(max_length=255)
    is_active = models.BooleanField(default=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    initiated_by = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.name