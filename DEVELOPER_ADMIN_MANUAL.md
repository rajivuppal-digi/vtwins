# VTWINS Developer and Admin Manual

## 1. Project Overview

VTWINS is a Django REST Framework-based e-commerce backend for Indian traditional wear such as sarees, lehengas, and ethnic clothing. The project supports user authentication, product browsing, reviews, cart management, orders, and payment integration.

### Project Purpose
- Provide a backend API for an online traditional wear store
- Support secure user sign-up and login
- Allow customers to browse products and place orders
- Give admins control over products, orders, and users

### Technology Stack
- Python 3.11
- Django 4.2.11
- Django REST Framework 3.14.0
- PostgreSQL
- psycopg2-binary
- Stripe for payment simulation
- django-cors-headers
- django-filter

---

## 2. Project Architecture

### Main Applications
- users: authentication, profiles, login/logout, profile update
- products: categories, products, product images, reviews
- orders: cart, order creation, order history, payment processing
- config: project settings and URL routing

### URL Structure
- /admin/ -> Django admin panel
- /api/auth/register/ -> user registration
- /api/auth/login/ -> login
- /api/auth/logout/ -> logout
- /api/auth/profile/ -> profile details
- /api/products/ -> list products
- /api/products/featured/ -> featured products
- /api/products/{id}/add_review/ -> add review
- /api/orders/cart/list/ -> get cart
- /api/orders/cart/add_item/ -> add item to cart
- /api/orders/cart/update_item/ -> update quantity
- /api/orders/cart/remove_item/ -> remove item
- /api/orders/orders/list/ -> user orders
- /api/orders/orders/create_order/ -> create order
- /api/orders/orders/process_payment/ -> payment processing
- /api/orders/orders/order_detail/ -> order details

---

## 3. Application Design Details

### 3.1 Users Application
Purpose:
- Register users
- Authenticate users
- Manage profiles
- Token-based authentication

Key files:
- users/models.py
- users/views.py
- users/serializers.py
- users/urls.py

Models:
- UserProfile
  - phone
  - address
  - city
  - state
  - zip_code
  - country
  - profile_image

API features:
- Register new user
- Login and get auth token
- Logout and invalidate token
- View/update profile

### 3.2 Products Application
Purpose:
- Manage product catalog
- Support categories
- Display featured products
- Allow user reviews

Key files:
- products/models.py
- products/views.py
- products/serializers.py
- products/urls.py

Models:
- Category
- Product
- ProductImage
- Review

Features:
- Category-based browsing
- Search and filter on products
- Featured product listing
- Review and rating system

### 3.3 Orders Application
Purpose:
- Manage shopping cart
- Create orders from cart items
- Track order history
- Process payments using Stripe

Key files:
- orders/models.py
- orders/views.py
- orders/serializers.py
- orders/urls.py

Models:
- Cart
- CartItem
- Order
- OrderItem

Features:
- Add/remove/update cart items
- Create order from current cart
- Store shipping details
- Payment status tracking

---

## 4. Database Design

### Database Name
- vtwins_db

### Main Tables / Models
- auth_user
- users_userprofile
- products_category
- products_product
- products_productimage
- products_review
- orders_cart
- orders_cartitem
- orders_order
- orders_orderitem

### Relationships
- One user has one profile
- One category contains many products
- One product has many images and reviews
- One cart belongs to one user
- One order belongs to one user
- One order contains many order items

---

## 5. Setup Instructions for Developer/Admin

### 5.1 Prerequisites
- Python 3.11
- PostgreSQL installed and running
- Git or project folder available

### 5.2 Create Virtual Environment
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 5.3 Install Dependencies
```powershell
pip install -r requirements.txt
```

### 5.4 Configure Environment
The project uses a local .env file. It contains database settings and other configuration.

### 5.5 Start PostgreSQL and Create Database
If PostgreSQL is installed locally:
```powershell
psql -U postgres -c "CREATE DATABASE vtwins_db;"
```

### 5.6 Run Migrations
```powershell
python manage.py migrate
```

### 5.7 Create Superuser
```powershell
python manage.py createsuperuser
```

### 5.8 Run the Server
```powershell
python manage.py runserver
```

Access URLs:
- http://localhost:8000/
- http://localhost:8000/admin/

---

## 6. Admin Credentials

### Django Admin Login
- Username: 1979r
- Password: Airtel#1979

### Database Credentials
- Database Name: vtwins_db
- DB User: postgres
- DB Password: Airtel#1979
- Host: localhost
- Port: 5432

### Sample App User Credentials
- Username: user1
- Password: pass123

---

## 7. Default Project Data / Demo Notes

The system is designed for testing with:
- Users can register and login through API
- Admin can add products and manage orders through Django admin
- Products can be viewed publicly
- Authenticated users can add items to cart and place orders

---

## 8. Interview Explanation Guide

A student can explain the project as follows:

1. This project is a backend e-commerce system for Indian ethnic wear.
2. It uses Django REST Framework to expose APIs.
3. The users app manages authentication and profiles.
4. The products app handles categories, products, images, and reviews.
5. The orders app manages carts, order creation, and payments.
6. PostgreSQL is used as the database.
7. Django admin is used by administrators to manage content.
8. Stripe is integrated for payment processing.

---

## 9. Common Interview Questions and Answers

### Q1. What is the purpose of this project?
A: It is a backend API for a traditional wear e-commerce website.

### Q2. Which framework is used?
A: Django and Django REST Framework.

### Q3. What is the role of PostgreSQL?
A: It stores all project data such as users, products, orders, and reviews.

### Q4. How does authentication work?
A: Users register and login using token-based authentication.

### Q5. How are orders handled?
A: Customers add items to the cart and create an order; payment and order status are processed in the orders module.

---

## 10. Summary

VTWINS is a complete backend e-commerce project that demonstrates:
- Django app-based architecture
- RESTful API development
- Database modeling
- Authentication and authorization
- Order processing
- Admin panel management
