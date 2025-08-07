from django.db import models

# Create your models here.


class Accountmodel(models.Model):
    
    accountnumber = models.CharField(max_length=10)
    holder_name   = models.CharField(max_length=10)
    balance       = models.IntegerField()
    
    
# class transaction(models.Model):
    
#     from_account = models.ForeignKey(Accountmodel, on_delete=models)
#     to_account = models.ForeignKey(Accountmodel, on_delete=models)
#     amount = models.IntegerField()
    
    