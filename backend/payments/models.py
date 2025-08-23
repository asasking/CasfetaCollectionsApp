from django.db import models
from a.models import CasfetaBranch, CasfetaDistrict, CasfetaRegion
import decimal

av = decimal.Decimal('0.15')
_15Payments_status = (
    ("submitted", "Submitted"),
    ("failed", "Failed"),
    ("processing", "Processing")

)


class NationalPaymentInfo(models.Model):
    national_bank_account = models.CharField(max_length=100)
    last_payment_date = models.DateTimeField(null=True, blank=True)


class RegionPaymentInfo(models.Model):
    region = models.ForeignKey(
        CasfetaRegion, related_name='region_payment_info',
        on_delete=models.CASCADE)
    region_bank_account = models.CharField(max_length=100)
    last_payment_date = models.DateTimeField(null=True, blank=True)


class DistrictPaymentInfo(models.Model):
    district = models.ForeignKey(
        CasfetaDistrict, related_name='district_payment_info',
        on_delete=models.CASCADE)
    district_bank_account = models.CharField(max_length=100)
    last_payment_date = models.DateTimeField(null=True, blank=True)


class _15Payments(models.Model):
    CasfetaBranch_branch = models.ForeignKey(
        CasfetaBranch, related_name='15payments',
        on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    district_submission_status = models.CharField(choices=_15Payments_status,
                                                  max_length=50
                                                  )
    region_submission_status = models.CharField(choices=_15Payments_status,
                                                max_length=50
                                                )
    region_submission_status = models.CharField(choices=_15Payments_status,
                                                max_length=50
                                                )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
