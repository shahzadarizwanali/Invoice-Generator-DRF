from django.db import models
from django_countries.fields import CountryField
from decimal import Decimal


class Company(models.Model):
    # logo = models.ImageField(upload_to="", blank=True, null=True)
    company_name = models.CharField(max_length=100)
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=255)
    zip_code = models.CharField(max_length=20, default="00000")
    country = CountryField()

    def __str__(self):
        return self.company_name


class Client(models.Model):
    company_name = models.CharField(max_length=100)
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=255)
    zip_code = models.CharField(max_length=20, default="00000")
    country = CountryField()

    def __str__(self):
        return self.company_name


class Invoice(models.Model):
    company = models.ForeignKey(
        Company, on_delete=models.CASCADE, related_name="invoices"
    )
    client = models.ForeignKey(
        Client, on_delete=models.CASCADE, related_name="invoices"
    )
    invoice_no = models.CharField(max_length=50, unique=True)
    issue_date = models.DateField()
    due_date = models.DateField(blank=True, null=True)
    subtotal = models.DecimalField(
        max_digits=12, decimal_places=2, default=Decimal("0.00")
    )
    tax_total = models.DecimalField(
        max_digits=12, decimal_places=2, default=Decimal("0.00")
    )
    total = models.DecimalField(
        max_digits=12, decimal_places=2, default=Decimal("0.00")
    )

    def __str__(self):
        return f"Invoice #{self.invoice_no} - {self.client.company_name}"


class InvoiceItem(models.Model):
    invoice = models.ForeignKey(Invoice, related_name="items", on_delete=models.CASCADE)
    description = models.CharField(max_length=255)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    unit_price = models.DecimalField(max_digits=12, decimal_places=2)
    tax_rate = models.DecimalField(
        max_digits=5, decimal_places=2, default=Decimal("0.00")
    )
    amount = models.DecimalField(
        max_digits=12, decimal_places=2, default=Decimal("0.00")
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        subtotal = (self.quantity or 0) * (self.unit_price or 0)
        tax_amount = subtotal * (self.tax_rate or 0) / Decimal("100")
        self.amount = subtotal + tax_amount
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.description} ({self.invoice.invoice_no})"
