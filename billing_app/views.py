from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from .models import Product, Purchase, PurchaseItem
from django.urls import reverse
from django.http import JsonResponse
import math, logging
from .utils import calculate_balance_denominations, render_to_pdf, send_invoice_async


logger = logging.getLogger(__name__)


class CreateBillView(View):
    def get(self, request):
        try:
            products = Product.objects.all()
            return render(request, 'create_bill.html', {
                'products': products,
            })
        except Exception as e:
            logger.exception('Exception {}'.format(e.args))
            return JsonResponse({'status': 'fail', 'message': 'Something went wrong Please try again','error' : e},status=500)


    def post(self, request):
        try:
            data = request.POST
            customer_email = data.get('customer_email')
            paid_amount = float(data.get('paid_amount') or 0)
            product_ids = data.getlist('product_id[]')
            quantities = data.getlist('quantity[]')
            
            denom = {'500' : data.get('deno_500', 0),
            '200' : data.get('deno_200', 0),
            '100' : data.get('deno_100', 0),
            '50' : data.get('deno_50', 0),
            '20' : data.get('deno_20', 0),
            '10' : data.get('deno_10', 0),
            '5' : data.get('deno_5', 0),
            '1' : data.get('deno_1', 0)}

            purchase = Purchase.objects.create(customer_email=customer_email,
                            paid_amount=paid_amount,denominations=denom)
            total = total_net = total_tax = 0.0
            for pid, qty in zip(product_ids, quantities):
                if not pid:
                    continue
                qty = int(qty or 0)
                try:
                    product = Product.objects.get(product_id=pid)
                except Product.DoesNotExist:
                    continue
                price = product.price_per_unit
                tax = product.tax_percentage
                tot_price = price * qty
                total_net += tot_price
                tax_amt = tot_price * tax / 100
                total_tax += tax_amt
                
                PurchaseItem.objects.create(purchase=purchase, product=product,quantity=qty, total_price=tot_price, tax_amount=tax_amt)
                
                total += (price * qty) * (1 + tax / 100)
                product.available_stocks = max(0, product.available_stocks - qty)
                product.save()

            total_net_price = math.floor(total)
            balance_amount = paid_amount - total_net_price
            bal_denom = calculate_balance_denominations(balance_amount)
            purchase.total_price = round(total,2)
            purchase.total_net_price = total_net_price
            purchase.total_net = round(total_net,2)
            purchase.total_tax = round(total_tax,2)

            purchase.balance_payable_amount = round(balance_amount,2)
            purchase.balance_denominations = bal_denom
            purchase.save()

            try:
                context = {
                'purchase': purchase,
                'given_denominations': denom,
                'balance_denominations': bal_denom,
                'change': purchase.balance_payable_amount or 0
                }

                pdf_data = render_to_pdf('bill_detail.html', context)

                if pdf_data:
                    send_invoice_async(
                        subject=f"Invoice #{purchase.id}",
                        message="Dear customer,\n\nThank you for your purchase. \n\nPlease find attached your invoice.\n\nRegards,\nBilling Team",
                        recipient=purchase.customer_email,
                        pdf_bytes=pdf_data,
                        filename=f"invoice_{purchase.id}.pdf"
                    )
            except:
                logger.info('Email is not delivered')
            return redirect(reverse('billing:bill_detail', args=[purchase.id]))
        
        except Exception as e:
            logger.exception('Exception {}'.format(e.args))
            return JsonResponse({'status': 'fail',
                                  'message': 'Something went wrong Please try again','error': str(e)},status=500)

class BillDetailView(View):
    def get(self, request, pk):
        try:
            purchase = get_object_or_404(Purchase, pk=pk)
            given_denominations = purchase.denominations or {}
            balance_denominations = purchase.balance_denominations or {}
            
            return render(request, 'bill_detail.html', {
                'purchase': purchase,
                'given_denominations': given_denominations,
                'balance_denominations': balance_denominations,
            })
        except Exception as e:
            logger.exception('Exception {}'.format(e.args))
            return JsonResponse({'status': 'fail',
                                  'message': 'Something went wrong Please try again','error': str(e)},status=500)


class PurchaseListView(View):
    def get(self, request):
        try:
            purchases = Purchase.objects.order_by('-purchase_date')[:100]
            return render(request, 'purchase_list.html', {
                'purchases': purchases
            })
        except Exception as e:
            logger.exception('Exception {}'.format(e.args))
            return JsonResponse({'status': 'fail','message': 'Something went wrong Please try again','error': str(e)},status=500)

