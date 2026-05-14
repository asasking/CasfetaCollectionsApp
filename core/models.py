from django.db import models

class Region(models.Model):
    name = models.CharField(max_length=255)



    def __str__(self):
        return self.name
    
class District(models.Model):
    name = models.CharField(max_length=255)
    region = models.ForeignKey(Region, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.name} ({self.region.name})'
    
class CasfetaBranch(models.Model):
    name = models.CharField(max_length=255)
    district = models.ForeignKey(District, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.name} ({self.district.name}, {self.district.region.name})'
    
    