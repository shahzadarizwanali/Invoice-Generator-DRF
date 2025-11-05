from rest_framework import serializers
from .models import Company, Client, Invoice, InvoiceItem
from decimal import Decimal


class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = (
            "id",
            "company_name",
            "name",
            "address",
            "zip_code",
            "country",
            # "logo",
        )


class ClientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = ("id", "company_name", "name", "address", "zip_code", "country")


class InvoiceItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = InvoiceItem
        fields = ("id", "description", "quantity", "unit_price", "tax_rate", "amount")
        read_only_fields = ("amount",)


class InvoiceSerializer(serializers.ModelSerializer):
    company = CompanySerializer()
    client = ClientSerializer()
    items = InvoiceItemSerializer(many=True)

    subtotal = serializers.ReadOnlyField()
    tax_total = serializers.ReadOnlyField()
    total = serializers.ReadOnlyField()

    class Meta:
        model = Invoice
        fields = (
            "invoice_no",
            "issue_date",
            "due_date",
            "company",
            "client",
            "items",
            "subtotal",
            "tax_total",
            "total",
        )

    def create(self, validated_data):
        company_data = validated_data.pop("company")
        client_data = validated_data.pop("client")
        items_data = validated_data.pop("items", [])

        company, _ = Company.objects.get_or_create(
            company_name=company_data.get("company_name"), defaults=company_data
        )
        client, _ = Client.objects.get_or_create(
            company_name=client_data.get("company_name"), defaults=client_data
        )

        invoice = Invoice.objects.create(
            invoice_no=validated_data.get("invoice_no"),
            issue_date=validated_data.get("issue_date"),
            due_date=validated_data.get("due_date"),
            company=company,
            client=client,
        )

        subtotal = Decimal("0.00")
        total_tax = Decimal("0.00")

        for item in items_data:
            qty = Decimal(str(item.get("quantity")))
            up = Decimal(str(item.get("unit_price")))
            tax_rate = Decimal(str(item.get("tax_rate", "0.00")))
            item_subtotal = qty * up
            item_tax = item_subtotal * tax_rate / Decimal("100")
            item_amount = item_subtotal
            subtotal += item_subtotal
            total_tax += item_tax

            InvoiceItem.objects.create(
                invoice=invoice,
                description=item.get("description"),
                quantity=qty,
                unit_price=up,
                tax_rate=tax_rate,
                amount=item_amount,
            )

        invoice.subtotal = subtotal
        invoice.tax_total = total_tax
        invoice.total = subtotal + total_tax
        invoice.save()

        return invoice
