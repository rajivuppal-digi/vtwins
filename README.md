# VTWINS - Indian Traditional Wear E-Commerce Backend

A Django REST Framework backend for an Indian traditional wear (sarees, lehengas, etc.) e-commerce platform.

## Features

- **User Authentication**: Registration, login, logout with token-based authentication
- **User Profiles**: Store user address, phone, and profile information
- **Product Catalog**: Browse products by category with search and filtering
- **Product Images**: Multiple images per product with gallery support
- **Reviews & Ratings**: User reviews with ratings for products
- **Shopping Cart**: Add/remove/update items in cart
- **Orders**: Create orders from cart items with shipping details
- **Payment Integration**: Stripe payment gateway integration
- **Order Management**: Track order status and payment status
- **Admin Panel**: Manage products, categories, orders, and users

## Tech Stack

- **Framework**: Django 4.2.11
- **API**: Django REST Framework 3.14.0
- **Database**: PostgreSQL
- **Authentication**: Token-based + Session
- **Payment**: Stripe
- **CORS**: django-cors-headers

## Installation

### Prerequisites

- Python 3.8+
- PostgreSQL
- pip

### Setup Steps

1. **Clone/Extract the project**
```bash
cd vtwins
```

2. **Create virtual environment**
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Setup environment variables**
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. **Setup PostgreSQL**
```bash
# Create database
createdb vtwins_db

# Or in psql:
CREATE DATABASE vtwins_db;
```

6. **Run migrations**
```bash
python manage.py migrate
```

7. **Create superuser**
```bash
python manage.py createsuperuser
```

8. **Run development server**
```bash
python manage.py runserver
```

Access the API at `http://localhost:8000`

## API Endpoints

### Authentication
- `POST /api/auth/register/` - Register new user
- `POST /api/auth/login/` - Login user
- `POST /api/auth/logout/` - Logout user
- `GET /api/auth/profile/` - Get user profile (authenticated)
- `PATCH /api/auth/update_profile/` - Update user profile (authenticated)

### Products
- `GET /api/products/` - List all products with filters
- `GET /api/products/{id}/` - Get product details
- `GET /api/products/featured/` - Get featured products
- `POST /api/products/{id}/add_review/` - Add review to product (authenticated)
- `GET /api/products/categories/` - List categories

### Shopping Cart
- `GET /api/orders/cart/list/` - Get cart (authenticated)
- `POST /api/orders/cart/add_item/` - Add item to cart (authenticated)
- `PATCH /api/orders/cart/update_item/` - Update cart item quantity (authenticated)
- `DELETE /api/orders/cart/remove_item/` - Remove item from cart (authenticated)

### Orders
- `GET /api/orders/orders/list/` - Get user orders (authenticated)
- `POST /api/orders/orders/create_order/` - Create order from cart (authenticated)
- `POST /api/orders/orders/process_payment/` - Process payment via Stripe (authenticated)
- `GET /api/orders/orders/order_detail/` - Get order details (authenticated)

## Project Structure

```
vtwins/
├── config/              # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── users/              # User app
│   ├── models.py       # UserProfile model
│   ├── views.py
│   ├── serializers.py
│   ├── urls.py
│   └── signals.py
├── products/           # Products app
│   ├── models.py       # Product, Category, Review models
│   ├── views.py
│   ├── serializers.py
│   ├── urls.py
│   └── admin.py
├── orders/            # Orders app
│   ├── models.py      # Cart, Order, OrderItem models
│   ├── views.py
│   ├── serializers.py
│   ├── urls.py
│   ├── signals.py
│   └── admin.py
├── manage.py
├── requirements.txt
└── .env.example
```

## Database Models

### User Models
- **UserProfile**: Extended user profile with address and contact info

### Product Models
- **Category**: Product categories
- **Product**: Products with pricing, stock, ratings
- **ProductImage**: Multiple images per product
- **Review**: User reviews and ratings

### Order Models
- **Cart**: Shopping cart per user
- **CartItem**: Items in cart
- **Order**: Orders with shipping and payment info
- **OrderItem**: Items in order

## Admin Panel

Access Django admin at `http://localhost:8000/admin/`

Manage:
- Products and categories
- Orders and cart items
- User profiles
- Product reviews

## Stripe Integration

1. Get Stripe API keys from https://stripe.com
2. Add to `.env`:
```
STRIPE_PUBLIC_KEY=pk_test_xxx
STRIPE_SECRET_KEY=sk_test_xxx
```

## Frontend Integration

Example frontend requests:

```javascript
// Register
POST /api/auth/register/
{ "username": "user", "email": "user@test.com", "password": "pass123", "password2": "pass123" }

// Get Products
GET /api/products/?category=1&search=saree

// Add to Cart
POST /api/orders/cart/add_item/
{ "product_id": 1, "quantity": 2 }

// Create Order
POST /api/orders/orders/create_order/
{ "shipping_address": "123 Street", "shipping_city": "Delhi", "phone": "9999999999", ... }

// Process Payment
POST /api/orders/orders/process_payment/
{ "order_id": 1, "stripeToken": "tok_xxx" }
```

## Notes

- All timestamps use Asia/Kolkata timezone
- Currency is INR (Indian Rupees) for Stripe
- Product stock is tracked and decremented on order
- Cart is automatically created for new users
- User profile is automatically created on registration

## License

MIT

## Support

For issues and questions, contact: support@vtwins.com
