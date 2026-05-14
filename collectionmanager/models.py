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

SUBMISSION_STATUS_CHOICES = [
    ('pending', 'PENDING'),
    ('failed', 'FAILED'),
    ('success', 'SUCCESS'),
]
from core.models import Region, District, CasfetaBranch

class DistrictSettlementAccount(models.Model):
    account_number = models.CharField(max_length=20)
    bank_name = models.CharField(max_length=255)
    district = models.ForeignKey(District, on_delete=models.CASCADE)

    def __str__(self):

        return f'{self.account_number} - {self.bank_name} ({self.district.name}, {self.district.region.name})'

class RegionSettlementAccount(models.Model):
    account_number = models.CharField(max_length=20)
    bank_name = models.CharField(max_length=255)
    region = models.ForeignKey(Region, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.account_number} - {self.bank_name} ({self.region.name})'

class NationalSettlementAccount(models.Model):
    account_number = models.CharField(max_length=20)
    bank_name = models.CharField(max_length=255)

    def __str__(self):
        return f'{self.account_number} - {self.bank_name} (NATIONAL)'

class CustomSettlementAccount(models.Model):
    account_number = models.CharField(max_length=20)
    bank_name = models.CharField(max_length=255)
    
    def __str__(self):
        return f'{self.account_number} - {self.bank_name} ({self.region.name}, {self.district.name}, {self.casfeta_branch.name})'



class Collection(models.Model):

    name = models.CharField(max_length=255)
    collection_type = models.CharField(
        max_length=20,
        choices=COLLECTION_TYPES)
    collection_level = models.CharField(
        max_length=20,
        choices=COLLECTION_LEVELS
        )
    
    custom_settlement_account = models.ForeignKey(
        CustomSettlementAccount,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='collections')
    


    is_open = models.BooleanField(default=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    initiated_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='initiated_collections'
    )

    def __str__(self):
        return self.name
    
class SubmittedBranchCollection(models.Model):
    collection = models.ForeignKey(Collection, on_delete=models.CASCADE, related_name='submitted_branch_collections')
    casfeta_branch = models.ForeignKey(CasfetaBranch, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2,
                                 help_text="Amount collected for this branch")
    
    collection_timeframe = models.CharField(max_length=255, blank=True, null=True,
                                    help_text="Timeframe for the collection (e.g., 'January 2024')")
    submitted_at = models.DateTimeField(auto_now_add=True)
    submission_status = models.CharField(max_length=20, default='pending',
                                         choices=SUBMISSION_STATUS_CHOICES,
                                         help_text="Status of the submission (e.g., 'pending', 'approved', 'rejected')")
    transaction_id = models.CharField(max_length=255, blank=True, null=True,
                                      help_text="Transaction ID from the payment gateway")
    def __str__(self):
        return f'{self.collection.name} - {self.casfeta_branch.name} - {self.amount}'
    


class AdvancedCollection(models.Model):
    collection = models.ForeignKey(Collection, on_delete=models.CASCADE, related_name='%(class)s_collections')
    amount_received = models.DecimalField(max_digits=10, decimal_places=2,
                                 help_text="Amount collected for this district",
                                 blank=False, null=False)
    
    amount_staying = models.DecimalField(max_digits=10, decimal_places=2,
                                         blank=False, null=False,
                                         help_text="Amount staying in this district")
    collection_timeframe = models.CharField(max_length=255, blank=True, null=True,
                                    help_text="Timeframe for the collection (e.g., 'January 2024')")
    submitted_at = models.DateTimeField(auto_now_add=True)
    
    submission_status = models.CharField(max_length=20, default='pending',
                                         choices=SUBMISSION_STATUS_CHOICES,
                                         help_text="Status of the submission (e.g., 'pending', 'approved', 'rejected')")
    transaction_id = models.CharField(max_length=255, blank=True, null=True,
                                      help_text="Transaction ID from the payment gateway")
    class Meta:
        abstract = True 



class SubmittedDistrictCollection(AdvancedCollection):
    
    district = models.ForeignKey(District, on_delete=models.CASCADE)
    
    from_branch = models.ForeignKey(CasfetaBranch, on_delete=models.SET_NULL, null=True, blank=True,
                                    help_text="Branch from which the collection was submitted")
    
    def __str__(self):
        return f'{self.collection.name} - {self.district.name} - {self.amount_received} (Staying: {self.amount_staying})'
    

class SubmittedRegionCollection(AdvancedCollection):
    region = models.ForeignKey(Region, on_delete=models.CASCADE)
    
    from_district = models.ForeignKey(District, on_delete=models.SET_NULL, null=True, blank=True,
                                    help_text="District from which the collection was submitted")
    
    
    def __str__(self):
        return f'{self.collection.name} - {self.region.name} - {self.amount_received} (Staying: {self.amount_staying})'
    

class SubmittedNationalCollection(AdvancedCollection):
        
    from_region = models.ForeignKey(Region, on_delete=models.SET_NULL, null=True, blank=True,
                                    help_text="Region from which the collection was submitted")
    
    def __str__(self):
        return f'{self.collection.name} - NATIONAL - {self.amount_received} (Staying: {self.amount_staying})'