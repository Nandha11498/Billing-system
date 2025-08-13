from rest_framework import serializers
from .models import Product, Purchase, PurchaseItem, Denomination

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

class PurchaseItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = PurchaseItem
        fields = '__all__'

class PurchaseSerializer(serializers.ModelSerializer):
    items = PurchaseItemSerializer(many=True, read_only=True)

    class Meta:
        model = Purchase
        fields = '__all__'

class DenominationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Denomination
        fields = '__all__'


