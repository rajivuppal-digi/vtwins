# Quick Start Guide

## Development Setup

1. **Install Python packages**
```bash
pip install -r requirements.txt
```

2. **Configure database** in `.env`:
```
DB_NAME=vtwins_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

3. **Run migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

4. **Create admin account**
```bash
python manage.py createsuperuser
```

5. **Start server**
```bash
python manage.py runserver
```

## Creating Sample Data

Add categories and products via Django admin at `/admin/`

### Sample Category:
- Name: Traditional Sarees
- Description: Authentic Indian sarees

### Sample Product:
- Name: Silk Saree
- Category: Traditional Sarees
- Price: 5999.00
- Stock: 50
- Description: Elegant silk saree...

## Testing the API

Use curl or Postman:

```bash
# Register user
curl -X POST http://localhost:8000/api/auth/register/ \
  -d '{"username":"test","email":"test@test.com","password":"test1234","password2":"test1234"}' \
  -H "Content-Type: application/json"

# Login
curl -X POST http://localhost:8000/api/auth/login/ \
  -d '{"username":"test","password":"test1234"}' \
  -H "Content-Type: application/json"

# Get products
curl http://localhost:8000/api/products/

# Add to cart (with token)
curl -X POST http://localhost:8000/api/orders/cart/add_item/ \
  -d '{"product_id":1,"quantity":2}' \
  -H "Authorization: Token YOUR_TOKEN" \
  -H "Content-Type: application/json"
```

## Troubleshooting

**Issue: Database connection error**
- Verify PostgreSQL is running
- Check DB credentials in .env
- Ensure database exists

**Issue: CORS error**
- Check CORS_ALLOWED_ORIGINS in .env

**Issue: Static files not found**
```bash
python manage.py collectstatic
```

## Production Deployment

1. Set `DEBUG=False` in .env
2. Generate strong SECRET_KEY
3. Configure allowed hosts
4. Use a production database
5. Setup proper static file serving
6. Use Gunicorn/uWSGI as app server
7. Setup SSL/HTTPS
8. Configure Stripe production keys

## API Documentation

Full API endpoints documented in README.md

For more details, check individual app models and serializers.
