# APMC E-Commerce API Documentation

## REST API Endpoints Reference

**Base URL**: `/api/`

---

## Authentication

The API uses Token Authentication and Session Authentication.

### Get Auth Token

**Endpoint**: `POST /api/auth/login/`

**Request:**
```json
{
    "username": "user@example.com",
    "password": "password123"
}
```

**Response:**
```json
{
    "token": "9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b"
}
```

**Usage:**
```
Authorization: Token 9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b
```

---

## Products API

### List All Products

**Endpoint**: `GET /api/products/`

**Query Parameters:**
- `page`: Page number (default: 1)
- `search`: Search term
- `category`: Filter by category ID
- `is_featured`: true/false
- `is_bestseller`: true/false
- `ordering`: created_at, price, name (prefix with - for descending)

**Example:**
```
GET /api/products/?page=1&search=laptop&ordering=-price
```

**Response:**
```json
{
    "count": 100,
    "next": "http://localhost:8000/api/products/?page=2",
    "previous": null,
    "results": [
        {
            "id": 1,
            "name": "Product Name",
            "slug": "product-name",
            "category": {
                "id": 1,
                "name": "Category Name",
                "slug": "category-name",
                "category_type": "import",
                "products_count": 25
            },
            "description": "Product description",
            "short_description": "Short desc",
            "price": "999.99",
            "compare_price": "1299.99",
            "sku": "PROD-001",
            "stock": 50,
            "brand": "Brand Name",
            "weight": "1.50",
            "is_active": true,
            "is_featured": true,
            "is_bestseller": false,
            "is_new": true,
            "images": [
                {
                    "id": 1,
                    "image": "/media/products/image1.jpg",
                    "alt_text": "Product image",
                    "is_primary": true,
                    "order": 0
                }
            ],
            "discount_percentage": 23,
            "is_in_stock": true,
            "created_at": "2024-01-15T10:30:00Z",
            "updated_at": "2024-01-15T10:30:00Z"
        }
    ]
}
```

### Get Single Product

**Endpoint**: `GET /api/products/{id}/`

**Response:**
```json
{
    "id": 1,
    "name": "Product Name",
    ...
}
```

### Get Featured Products

**Endpoint**: `GET /api/products/featured/`

**Response:**
```json
[
    {
        "id": 1,
        "name": "Featured Product",
        ...
    }
]
```

### Get Bestsellers

**Endpoint**: `GET /api/products/bestsellers/`

### Create Product (Admin Only)

**Endpoint**: `POST /api/products/`

**Request:**
```json
{
    "name": "New Product",
    "category_id": 1,
    "description": "Product description",
    "short_description": "Short desc",
    "price": "999.99",
    "sku": "PROD-NEW-001",
    "stock": 100
}
```

### Update Product (Admin Only)

**Endpoint**: `PUT /api/products/{id}/`

### Delete Product (Admin Only)

**Endpoint**: `DELETE /api/products/{id}/`

---

## Categories API

### List All Categories

**Endpoint**: `GET /api/categories/`

**Response:**
```json
[
    {
        "id": 1,
        "name": "Import Products",
        "slug": "import-products",
        "description": "Imported goods",
        "category_type": "import",
        "image": "/media/categories/import.jpg",
        "is_active": true,
        "products_count": 45,
        "created_at": "2024-01-01T00:00:00Z"
    }
]
```

### Get Category by Slug

**Endpoint**: `GET /api/categories/{slug}/`

---

## Orders API

### List User Orders

**Endpoint**: `GET /api/orders/`

**Authentication Required**: Yes

**Response:**
```json
{
    "count": 10,
    "results": [
        {
            "id": 1,
            "order_number": "APMC-20240115-ABC12345",
            "user": 5,
            "user_email": "customer@example.com",
            "status": "confirmed",
            "payment_status": "completed",
            "payment_method": "esewa",
            "billing_full_name": "John Doe",
            "billing_email": "john@example.com",
            "billing_phone": "+977-9841234567",
            "billing_address": "Kathmandu, Nepal",
            "billing_city": "Kathmandu",
            "billing_state": "Bagmati",
            "billing_country": "Nepal",
            "shipping_full_name": "John Doe",
            "shipping_address": "Delivery Address",
            "shipping_city": "Kathmandu",
            "subtotal": "5000.00",
            "discount_amount": "500.00",
            "shipping_cost": "100.00",
            "tax_amount": "0.00",
            "total": "4600.00",
            "items": [
                {
                    "id": 1,
                    "product_name": "Product Name",
                    "product_sku": "PROD-001",
                    "quantity": 2,
                    "price": "2500.00",
                    "total": "5000.00"
                }
            ],
            "created_at": "2024-01-15T10:30:00Z",
            "updated_at": "2024-01-15T11:00:00Z"
        }
    ]
}
```

### Get Single Order

**Endpoint**: `GET /api/orders/{id}/`

### Update Order Status (Admin Only)

**Endpoint**: `POST /api/orders/{id}/update_status/`

**Request:**
```json
{
    "status": "shipped"
}
```

**Possible Status Values:**
- pending
- confirmed
- processing
- shipped
- delivered
- cancelled
- refunded

---

## Refunds API

### List User Refunds

**Endpoint**: `GET /api/refunds/`

**Authentication Required**: Yes

**Response:**
```json
[
    {
        "id": 1,
        "refund_number": "REF-20240115-ABC123",
        "order": 5,
        "order_number": "APMC-20240115-XYZ789",
        "user": 10,
        "refund_type": "full",
        "reason": "damaged",
        "description": "Product arrived damaged",
        "amount": "4600.00",
        "status": "pending",
        "items": [
            {
                "id": 1,
                "order_item": 15,
                "product_name": "Product Name",
                "quantity": 2
            }
        ],
        "created_at": "2024-01-16T10:00:00Z",
        "updated_at": "2024-01-16T10:00:00Z"
    }
]
```

### Create Refund Request

**Endpoint**: `POST /api/refunds/`

**Request:**
```json
{
    "order": 5,
    "refund_type": "full",
    "reason": "damaged",
    "description": "Detailed description of the issue",
    "amount": "4600.00"
}
```

**Refund Types:**
- full
- partial

**Reason Choices:**
- damaged
- wrong_item
- defective
- not_as_described
- changed_mind
- other

### Approve Refund (Admin Only)

**Endpoint**: `POST /api/refunds/{id}/approve/`

### Reject Refund (Admin Only)

**Endpoint**: `POST /api/refunds/{id}/reject/`

**Request:**
```json
{
    "notes": "Reason for rejection"
}
```

---

## Payments API

### Process Payment

**Endpoint**: `POST /orders/process-payment/`

**Request:**
```json
{
    "order_id": 1,
    "payment_method": "esewa",
    "payment_details": {
        "transaction_id": "ESEWA123456"
    }
}
```

**Payment Methods:**
- cod (Cash on Delivery)
- esewa
- khalti
- connectips
- stripe

### eSewa Callback

**Endpoint**: `POST /orders/payment/esewa/callback/`

### Khalti Callback

**Endpoint**: `POST /orders/payment/khalti/callback/`

### ConnectIPS Callback

**Endpoint**: `POST /orders/payment/connectips/callback/`

### Stripe Callback

**Endpoint**: `POST /orders/payment/stripe/callback/`

---

## Error Responses

### 400 Bad Request

```json
{
    "error": "Invalid input",
    "details": {
        "field_name": ["This field is required."]
    }
}
```

### 401 Unauthorized

```json
{
    "detail": "Authentication credentials were not provided."
}
```

### 403 Forbidden

```json
{
    "detail": "You do not have permission to perform this action."
}
```

### 404 Not Found

```json
{
    "detail": "Not found."
}
```

### 500 Server Error

```json
{
    "error": "Internal server error",
    "message": "Something went wrong"
}
```

---

## Rate Limiting

- No rate limiting in development
- Production: 100 requests per hour per IP

---

## Pagination

All list endpoints support pagination:

```json
{
    "count": 100,
    "next": "http://localhost:8000/api/products/?page=3",
    "previous": "http://localhost:8000/api/products/?page=1",
    "results": [...]
}
```

Default page size: 20 items

---

## Testing

### Using cURL

```bash
# Get products
curl -X GET http://localhost:8000/api/products/

# Get product with auth
curl -X GET http://localhost:8000/api/orders/ \
  -H "Authorization: Token YOUR_TOKEN_HERE"

# Create refund
curl -X POST http://localhost:8000/api/refunds/ \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{"order":5,"refund_type":"full","reason":"damaged","description":"Item damaged","amount":"1000.00"}'
```

### Using Python Requests

```python
import requests

# Get products
response = requests.get('http://localhost:8000/api/products/')
products = response.json()

# Authenticated request
headers = {'Authorization': 'Token YOUR_TOKEN_HERE'}
response = requests.get('http://localhost:8000/api/orders/', headers=headers)
orders = response.json()

# Create refund
data = {
    'order': 5,
    'refund_type': 'full',
    'reason': 'damaged',
    'description': 'Product damaged',
    'amount': '1000.00'
}
response = requests.post(
    'http://localhost:8000/api/refunds/',
    headers=headers,
    json=data
)
refund = response.json()
```

---

## API Versioning

Current version: v1 (default)

Future versions will use:
- `/api/v2/products/`
- etc.

---

**For support**: support@apmc.com.np

**© 2024 A.P. Enterprises Multi Productions & Supplies Company**
