from rest_framework import generics, status
from rest_framework.response import Response
from .models import Invoice
from .serializers import InvoiceSerializer


class InvoiceView(generics.CreateAPIView):
    serializer_class = InvoiceSerializer
    queryset = Invoice.objects.all()

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        invoice = serializer.save()
        out_serializer = InvoiceSerializer(invoice)
        return Response(out_serializer.data, status=status.HTTP_201_CREATED)
