from django.urls import path
from .views import InvoiceView

urlpatterns = [
    path("generate-invoice/", InvoiceView.as_view(), name="generate-invoice"),
]
