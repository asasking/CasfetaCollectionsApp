from django.db import models


# Create your models here.
class CasfetaRegion(models.Model):
    region_name = models.CharField(max_length=100)
    active_casfeta_branches = models.IntegerField(default=0)


class CasfetaDistrict(models.Model):
    region = models.ForeignKey(
        CasfetaRegion, related_name='region',
        on_delete=models.CASCADE)
    district_name = models.CharField(
        max_length=100
    )


class CasfetaBranch(models.Model):
    branch_name = models.CharField(
        max_length=100
    )
    district = models.ForeignKey(
        CasfetaDistrict, related_name='district',
        on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    address = models.CharField(max_length=255)
