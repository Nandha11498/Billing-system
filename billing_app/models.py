from django.db import models

# Create your models here.

class Product(models.Model):
    name = models.CharField(max_length=100)
    product_id = models.CharField(max_length=50, unique=True)
    available_stocks = models.IntegerField()
    price_per_unit = models.FloatField()
    tax_percentage = models.FloatField(default=0)

    def __str__(self):
        return f"{self.name} ({self.product_id})"
    
    class Meta:
        db_table = 'product'

class Purchase(models.Model):
    customer_email = models.EmailField()
    purchase_date = models.DateTimeField(auto_now_add=True)
    
    total_price = models.FloatField(null=True, blank= True,help_text='total bill amount')
    paid_amount = models.FloatField(null=True, blank= True,help_text='total paid amount')
    total_net = models.FloatField(null=True, blank= True,help_text='total net amount')
    total_tax = models.FloatField(null=True, blank= True,help_text='total tax amount')
    total_net_price = models.FloatField(null=True, blank= True,help_text=' Net price with round down value')

    balance_payable_amount = models.FloatField(null=True, blank= True,help_text='balance payable to the customer')
    denominations = models.JSONField(null=True, blank= True)
    balance_denominations = models.JSONField(null=True, blank= True)

    def __str__(self):
        return f"Purchase {self.id} - {self.customer_email}"
    
    class Meta:
        db_table = 'purchase'

class PurchaseItem(models.Model):
    purchase = models.ForeignKey(Purchase, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    total_price = models.FloatField(help_text='only product amount')
    tax_amount = models.FloatField(help_text='only tax amount')

    @property
    def total_with_tax(self):
        return (self.total_price or 0) + (self.tax_amount or 0)

    class Meta:
        db_table = 'purchase_item'



