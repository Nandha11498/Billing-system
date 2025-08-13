# Billing-system

				Billing System – Documentation

Billing System – Documentation
1. Running the Project
1. Open a terminal in your project directory.
2. Install all packages in requirement.txt
3. Activate the virtual environment:
4. Run the server: (python manage.py runserver)
5. Open your browser and go to: http://127.0.0.1:8000
6. Use django admin to add product in Product table in database 
http://127.0.0.1:8000/admin/
2. Application Flow
Home / Billing Page
URL: http://127.0.0.1:8000
Purpose: Create a new bill.
Features:
- Enter Customer Email.
- Add multiple products with quantities.
- Enter Denominations (₹500, ₹200, ₹100, etc.).
- Enter Paid Amount.
- Clear button resets the form.
- Generate Bill button: Saves purchase in DB, calculates tax, stores denominations, calculates change, sends bill PDF to the customer email.
 
 Bill Detail Page
URL: /billing/<purchase_id>/
Shows: Customer details, purchased items, totals, denominations given, and change returned.
-We can also redirect to billing page or purchase list page by clicking below billing page or  purchase list url
 

 
Purchase List
URL: /billing/purchases/
-Shows last 100 purchases. Click on a purchase date to view bill details.
 
3. API Endpoints (DRF)
Method	Endpoint	Description
POST	/billing/create/	Create a new purchase
GET
GET	/billing/<int:pk>/
/billing/purchases/	Get purchase details
List latest 100 purchase detail
4. Database Models
- Product – Stores product details  (name, product ID, available stocks, price of one unit (float) and tax percentage(float))
- Purchase – Stores purchase info, total, paid amount, denominations
- PurchaseItem – Line items in a purchase
5. Email Sending
Triggered after Generate bill. Sends PDF invoice to customer. SMTP configured in settings.py. For Gmail, use an App Password (for mail send purpose).
 
6. Notes
Ensure EMAIL_HOST_USER and EMAIL_HOST_PASSWORD are set correctly in settings.py.
For Gmail, use an App Password, not your regular password.
Denominations are stored as JSON in the Purchase model.

