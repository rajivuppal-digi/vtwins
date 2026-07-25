# VTWINS User Manual

## 1. Welcome

VTWINS is an online backend application for browsing Indian traditional wear products, creating an account, adding products to the cart, and placing orders.

## 2. How to Access the Application

Open the application in your browser:
- Home/API: http://localhost:8000/
- Admin Panel: http://localhost:8000/admin/

If the server is not running, start it with:
```powershell
cd c:\vedansh\vtwins
.\venv\Scripts\python.exe manage.py runserver
```

## 3. User Registration

1. Open the registration API endpoint or use a client such as Postman or Thunder Client.
2. Send a POST request to:
   - /api/auth/register/
3. Provide:
   - username
   - email
   - password
   - password2

Example:
```json
{
  "username": "user1",
  "email": "user1@example.com",
  "password": "pass123",
  "password2": "pass123"
}
```

## 4. User Login

Send a POST request to:
- /api/auth/login/

Example:
```json
{
  "username": "user1",
  "password": "pass123"
}
```

On successful login, you will receive a token that must be used for authenticated requests.

## 5. Browse Products

Visit:
- /api/products/

You can also view featured products at:
- /api/products/featured/

## 6. Add a Review

Authenticated users can add a review to a product using:
- /api/products/{id}/add_review/

Example:
```json
{
  "rating": 5,
  "comment": "Great quality"
}
```

## 7. Shopping Cart

Authenticated users can use these endpoints:
- GET /api/orders/cart/list/
- POST /api/orders/cart/add_item/
- PATCH /api/orders/cart/update_item/
- DELETE /api/orders/cart/remove_item/

Example add item request:
```json
{
  "product_id": 1,
  "quantity": 2
}
```

## 8. Place an Order

1. Add items to the cart.
2. Send a POST request to:
   - /api/orders/orders/create_order/
3. Provide shipping details such as:
   - shipping_address
   - shipping_city
   - shipping_state
   - shipping_zip
   - shipping_country
   - phone

Example:
```json
{
  "shipping_address": "123 Main Street",
  "shipping_city": "Delhi",
  "shipping_state": "Delhi",
  "shipping_zip": "110001",
  "shipping_country": "India",
  "phone": "9999999999"
}
```

## 9. Payment

To simulate payment, use:
- /api/orders/orders/process_payment/

Example:
```json
{
  "order_id": 1,
  "stripeToken": "tok_visa"
}
```

## 10. Admin Access

Go to:
- http://localhost:8000/admin/

Login using:
- Username: 1979r
- Password: Airtel#1979

From the admin panel, the administrator can:
- Manage users
- Manage products
- Manage categories
- Manage orders
- Manage reviews

## 11. Important Credentials

### Admin Credentials
- Username: 1979r
- Password: Airtel#1979

### Database Credentials
- Database Name: vtwins_db
- Username: postgres
- Password: Airtel#1979
- Host: localhost
- Port: 5432

### Demo User Credentials
- Username: user1
- Password: pass123

## 12. Troubleshooting

If the app does not open:
- Make sure PostgreSQL is running
- Make sure the server is started with Django runserver
- Check that the database exists and the credentials are correct

## 13. Summary

This application allows users to:
- Create an account
- Login securely
- Browse products
- Add items to cart
- Create and manage orders
- Use admin tools for managing the store
