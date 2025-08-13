from django.urls import path
from billing_app.views import *


from django.urls import path
from .views import CreateBillView, BillDetailView, PurchaseListView, PurchaseListView

app_name = 'billing'

urlpatterns = [
    path('billing/create/', CreateBillView.as_view(), name='create_bill'),
    path('billing/<int:pk>/', BillDetailView.as_view(), name='bill_detail'),
    path('billing/purchases/', PurchaseListView.as_view(), name='purchase_list'),
]
