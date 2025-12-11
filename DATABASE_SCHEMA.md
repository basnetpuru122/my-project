# APMC E-Commerce Database Schema

## Database Structure Overview

---

## 📊 Entity Relationship Diagram (ERD)

### Core Entities and Relationships

```
┌─────────────────────┐
│      User           │
│ (accounts_user)     │
├─────────────────────┤
│ id (PK)             │
│ username            │
│ email (unique)      │
│ password            │
│ first_name          │
│ last_name           │
│ phone               │
│ address             │
│ city                │
│ state               │
│ country             │
│ postal_code         │
│ is_verified         │
│ created_at          │
└─────────────────────┘
         │
         │ 1:1
         ▼
┌─────────────────────┐
│   UserProfile       │
│(accounts_userprofile)│
├─────────────────────┤
│ id (PK)             │
│ user_id (FK)        │
│ company_name        │
│ tax_id              │
│ newsletter_subscribed│
└─────────────────────┘

┌─────────────────────┐
│    Category         │
│ (store_category)    │
├─────────────────────┤
│ id (PK)             │
│ name                │
│ slug (unique)       │
│ description         │
│ category_type       │
│ image               │
│ is_active           │
└─────────────────────┘
         │
         │ 1:N
         ▼
┌─────────────────────┐
│     Product         │
│ (store_product)     │
├─────────────────────┤
│ id (PK)             │
│ category_id (FK)    │
│ name                │
│ slug (unique)       │
│ description         │
│ price               │
│ compare_price       │
│ sku (unique)        │
│ stock               │
│ brand               │
│ weight              │
│ is_active           │
│ is_featured         │
│ is_bestseller       │
│ created_at          │
└─────────────────────┘
         │
         │ 1:N
         ▼
┌─────────────────────┐
│  ProductImage       │
│(store_productimage) │
├─────────────────────┤
│ id (PK)             │
│ product_id (FK)     │
│ image               │
│ alt_text            │
│ is_primary          │
│ order               │
└─────────────────────┘

User ──1:N──> Cart ──1:N──> CartItem ──N:1──> Product
User ──1:N──> Order ──1:N──> OrderItem ──N:1──> Product
User ──1:N──> Refund ──1:N──> RefundItem ──N:1──> OrderItem
User ──N:N──> Product (through Wishlist)
User ──1:N──> Review ──N:1──> Product
```

---

## 📋 Detailed Table Schemas

### 1. accounts_user

**Description**: Custom user model with extended fields

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | BigInteger | PK, Auto | Primary key |
| username | VARCHAR(150) | UNIQUE, NOT NULL | Username |
| email | VARCHAR(254) | UNIQUE, NOT NULL | Email address |
| password | VARCHAR(128) | NOT NULL | Hashed password |
| first_name | VARCHAR(150) | | First name |
| last_name | VARCHAR(150) | | Last name |
| phone | VARCHAR(20) | | Phone number |
| address | TEXT | | Street address |
| city | VARCHAR(100) | | City |
| state | VARCHAR(100) | | State/Province |
| country | VARCHAR(100) | DEFAULT 'Nepal' | Country |
| postal_code | VARCHAR(20) | | Postal code |
| date_of_birth | DATE | | Date of birth |
| profile_picture | VARCHAR(100) | | Profile image path |
| is_verified | BOOLEAN | DEFAULT false | Email verified |
| is_staff | BOOLEAN | DEFAULT false | Admin access |
| is_active | BOOLEAN | DEFAULT true | Account active |
| date_joined | DATETIME | AUTO | Registration date |
| created_at | DATETIME | AUTO | Created timestamp |
| updated_at | DATETIME | AUTO | Updated timestamp |

**Indexes:**
- `idx_email` on email
- `idx_username` on username

---

### 2. store_category

**Description**: Product categories

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | BigInteger | PK, Auto | Primary key |
| name | VARCHAR(200) | NOT NULL | Category name |
| slug | VARCHAR(200) | UNIQUE, NOT NULL | URL slug |
| description | TEXT | | Description |
| category_type | VARCHAR(20) | NOT NULL | Type (import/export/production/supplies) |
| image | VARCHAR(100) | | Image path |
| is_active | BOOLEAN | DEFAULT true | Active status |
| created_at | DATETIME | AUTO | Created timestamp |
| updated_at | DATETIME | AUTO | Updated timestamp |

**Indexes:**
- `idx_slug` on slug
- `idx_category_type` on category_type

---

### 3. store_product

**Description**: Product catalog

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | BigInteger | PK, Auto | Primary key |
| category_id | BigInteger | FK(store_category), NOT NULL | Category reference |
| name | VARCHAR(300) | NOT NULL | Product name |
| slug | VARCHAR(300) | UNIQUE, NOT NULL | URL slug |
| description | TEXT | NOT NULL | Full description |
| short_description | VARCHAR(500) | | Brief description |
| price | DECIMAL(10,2) | NOT NULL | Selling price |
| compare_price | DECIMAL(10,2) | | Original price |
| cost_price | DECIMAL(10,2) | | Cost price |
| sku | VARCHAR(100) | UNIQUE, NOT NULL | Stock keeping unit |
| stock | INTEGER | DEFAULT 0 | Available stock |
| low_stock_threshold | INTEGER | DEFAULT 10 | Low stock alert |
| brand | VARCHAR(200) | | Brand name |
| weight | DECIMAL(8,2) | | Weight in kg |
| dimensions | VARCHAR(100) | | L x W x H |
| meta_title | VARCHAR(200) | | SEO title |
| meta_description | TEXT | | SEO description |
| meta_keywords | VARCHAR(500) | | SEO keywords |
| is_active | BOOLEAN | DEFAULT true | Active status |
| is_featured | BOOLEAN | DEFAULT false | Featured product |
| is_bestseller | BOOLEAN | DEFAULT false | Bestseller |
| is_new | BOOLEAN | DEFAULT false | New arrival |
| created_at | DATETIME | AUTO | Created timestamp |
| updated_at | DATETIME | AUTO | Updated timestamp |

**Indexes:**
- `idx_slug` on slug
- `idx_sku` on sku
- `idx_created_at` on created_at
- `idx_category` on category_id

---

### 4. store_productimage

**Description**: Product images (multiple per product)

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | BigInteger | PK, Auto | Primary key |
| product_id | BigInteger | FK(store_product), NOT NULL | Product reference |
| image | VARCHAR(100) | NOT NULL | Image path |
| alt_text | VARCHAR(200) | | Alt text for SEO |
| is_primary | BOOLEAN | DEFAULT false | Primary image |
| order | INTEGER | DEFAULT 0 | Display order |
| created_at | DATETIME | AUTO | Created timestamp |

**Indexes:**
- `idx_product` on product_id

---

### 5. store_review

**Description**: Product reviews and ratings

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | BigInteger | PK, Auto | Primary key |
| product_id | BigInteger | FK(store_product), NOT NULL | Product reference |
| user_id | BigInteger | FK(accounts_user), NOT NULL | User reference |
| rating | INTEGER | 1-5, NOT NULL | Rating (1-5 stars) |
| title | VARCHAR(200) | NOT NULL | Review title |
| comment | TEXT | NOT NULL | Review text |
| is_verified_purchase | BOOLEAN | DEFAULT false | Verified buyer |
| is_approved | BOOLEAN | DEFAULT false | Admin approved |
| created_at | DATETIME | AUTO | Created timestamp |
| updated_at | DATETIME | AUTO | Updated timestamp |

**Constraints:**
- UNIQUE(product_id, user_id) - One review per user per product

---

### 6. store_wishlist

**Description**: User wishlist

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | BigInteger | PK, Auto | Primary key |
| user_id | BigInteger | FK(accounts_user), NOT NULL | User reference |
| product_id | BigInteger | FK(store_product), NOT NULL | Product reference |
| created_at | DATETIME | AUTO | Created timestamp |

**Constraints:**
- UNIQUE(user_id, product_id)

---

### 7. store_coupon

**Description**: Discount coupons

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | BigInteger | PK, Auto | Primary key |
| code | VARCHAR(50) | UNIQUE, NOT NULL | Coupon code |
| description | TEXT | | Description |
| discount_type | VARCHAR(20) | NOT NULL | percentage/fixed |
| discount_value | DECIMAL(10,2) | NOT NULL | Discount amount |
| min_purchase_amount | DECIMAL(10,2) | DEFAULT 0 | Minimum purchase |
| max_discount_amount | DECIMAL(10,2) | | Max discount cap |
| usage_limit | INTEGER | | Max uses |
| used_count | INTEGER | DEFAULT 0 | Times used |
| is_active | BOOLEAN | DEFAULT true | Active status |
| valid_from | DATETIME | NOT NULL | Start date |
| valid_to | DATETIME | NOT NULL | End date |
| created_at | DATETIME | AUTO | Created timestamp |

---

### 8. cart_cart

**Description**: Shopping carts

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | BigInteger | PK, Auto | Primary key |
| user_id | BigInteger | FK(accounts_user), NULL | User (if logged in) |
| session_key | VARCHAR(100) | | Session ID (guests) |
| created_at | DATETIME | AUTO | Created timestamp |
| updated_at | DATETIME | AUTO | Updated timestamp |

---

### 9. cart_cartitem

**Description**: Items in cart

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | BigInteger | PK, Auto | Primary key |
| cart_id | BigInteger | FK(cart_cart), NOT NULL | Cart reference |
| product_id | BigInteger | FK(store_product), NOT NULL | Product reference |
| quantity | INTEGER | NOT NULL, >0 | Quantity |
| created_at | DATETIME | AUTO | Created timestamp |
| updated_at | DATETIME | AUTO | Updated timestamp |

**Constraints:**
- UNIQUE(cart_id, product_id)

---

### 10. orders_order

**Description**: Customer orders

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | BigInteger | PK, Auto | Primary key |
| order_number | VARCHAR(100) | UNIQUE, NOT NULL | Order number |
| user_id | BigInteger | FK(accounts_user), NOT NULL | User reference |
| status | VARCHAR(20) | NOT NULL | Order status |
| payment_status | VARCHAR(20) | NOT NULL | Payment status |
| payment_method | VARCHAR(20) | NOT NULL | Payment method |
| payment_id | VARCHAR(200) | | Transaction ID |
| billing_full_name | VARCHAR(200) | NOT NULL | Billing name |
| billing_email | VARCHAR(254) | NOT NULL | Billing email |
| billing_phone | VARCHAR(20) | NOT NULL | Billing phone |
| billing_address | TEXT | NOT NULL | Billing address |
| billing_city | VARCHAR(100) | NOT NULL | Billing city |
| billing_state | VARCHAR(100) | NOT NULL | Billing state |
| billing_country | VARCHAR(100) | NOT NULL | Billing country |
| billing_postal_code | VARCHAR(20) | NOT NULL | Billing postal |
| shipping_full_name | VARCHAR(200) | NOT NULL | Shipping name |
| shipping_phone | VARCHAR(20) | NOT NULL | Shipping phone |
| shipping_address | TEXT | NOT NULL | Shipping address |
| shipping_city | VARCHAR(100) | NOT NULL | Shipping city |
| shipping_state | VARCHAR(100) | NOT NULL | Shipping state |
| shipping_country | VARCHAR(100) | NOT NULL | Shipping country |
| shipping_postal_code | VARCHAR(20) | NOT NULL | Shipping postal |
| subtotal | DECIMAL(10,2) | NOT NULL | Subtotal |
| discount_amount | DECIMAL(10,2) | DEFAULT 0 | Discount |
| shipping_cost | DECIMAL(10,2) | DEFAULT 0 | Shipping cost |
| tax_amount | DECIMAL(10,2) | DEFAULT 0 | Tax amount |
| total | DECIMAL(10,2) | NOT NULL | Total amount |
| coupon_id | BigInteger | FK(store_coupon), NULL | Coupon used |
| order_notes | TEXT | | Customer notes |
| admin_notes | TEXT | | Admin notes |
| created_at | DATETIME | AUTO | Created timestamp |
| updated_at | DATETIME | AUTO | Updated timestamp |

**Indexes:**
- `idx_order_number` on order_number
- `idx_status` on status
- `idx_created_at` on created_at

**Status Values:**
- pending, confirmed, processing, shipped, delivered, cancelled, refunded

**Payment Methods:**
- cod, esewa, khalti, connectips, stripe

---

### 11. orders_orderitem

**Description**: Items in an order

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | BigInteger | PK, Auto | Primary key |
| order_id | BigInteger | FK(orders_order), NOT NULL | Order reference |
| product_id | BigInteger | FK(store_product), NULL | Product (can be deleted) |
| product_name | VARCHAR(300) | NOT NULL | Product name snapshot |
| product_sku | VARCHAR(100) | NOT NULL | SKU snapshot |
| quantity | INTEGER | NOT NULL, >0 | Quantity |
| price | DECIMAL(10,2) | NOT NULL | Unit price snapshot |
| total | DECIMAL(10,2) | NOT NULL | Line total |

---

### 12. orders_refund

**Description**: Refund/Return requests

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | BigInteger | PK, Auto | Primary key |
| refund_number | VARCHAR(100) | UNIQUE, NOT NULL | Refund number |
| order_id | BigInteger | FK(orders_order), NOT NULL | Order reference |
| user_id | BigInteger | FK(accounts_user), NOT NULL | User reference |
| refund_type | VARCHAR(20) | NOT NULL | full/partial |
| reason | VARCHAR(50) | NOT NULL | Reason code |
| description | TEXT | NOT NULL | Detailed reason |
| amount | DECIMAL(10,2) | NOT NULL | Refund amount |
| status | VARCHAR(20) | NOT NULL | Refund status |
| admin_notes | TEXT | | Admin notes |
| approved_by_id | BigInteger | FK(accounts_user), NULL | Approver |
| created_at | DATETIME | AUTO | Created timestamp |
| updated_at | DATETIME | AUTO | Updated timestamp |

**Status Values:**
- pending, approved, rejected, processing, completed

**Reason Codes:**
- damaged, wrong_item, defective, not_as_described, changed_mind, other

---

### 13. pages_page

**Description**: CMS pages

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | BigInteger | PK, Auto | Primary key |
| title | VARCHAR(200) | NOT NULL | Page title |
| slug | VARCHAR(200) | UNIQUE, NOT NULL | URL slug |
| page_type | VARCHAR(20) | NOT NULL | Page type |
| content | TEXT | NOT NULL | Page content |
| meta_title | VARCHAR(200) | | SEO title |
| meta_description | TEXT | | SEO description |
| meta_keywords | VARCHAR(500) | | SEO keywords |
| is_active | BOOLEAN | DEFAULT true | Active status |
| created_at | DATETIME | AUTO | Created timestamp |
| updated_at | DATETIME | AUTO | Updated timestamp |

**Page Types:**
- home, about, import, export, productions, supplies, manpower, contact, custom

---

### 14. pages_banner

**Description**: Homepage banners/sliders

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | BigInteger | PK, Auto | Primary key |
| title | VARCHAR(200) | NOT NULL | Banner title |
| subtitle | VARCHAR(300) | | Subtitle |
| image | VARCHAR(100) | NOT NULL | Image path |
| link_url | VARCHAR(200) | | Link URL |
| link_text | VARCHAR(100) | | Link text |
| order | INTEGER | DEFAULT 0 | Display order |
| is_active | BOOLEAN | DEFAULT true | Active status |
| created_at | DATETIME | AUTO | Created timestamp |

---

### 15. pages_contactmessage

**Description**: Contact form submissions

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | BigInteger | PK, Auto | Primary key |
| name | VARCHAR(200) | NOT NULL | Sender name |
| email | VARCHAR(254) | NOT NULL | Sender email |
| phone | VARCHAR(20) | | Phone number |
| subject | VARCHAR(300) | NOT NULL | Message subject |
| message | TEXT | NOT NULL | Message content |
| is_read | BOOLEAN | DEFAULT false | Read status |
| is_replied | BOOLEAN | DEFAULT false | Reply status |
| admin_reply | TEXT | | Admin response |
| created_at | DATETIME | AUTO | Created timestamp |

---

### 16. pages_manpowerapplication

**Description**: Job applications

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | BigInteger | PK, Auto | Primary key |
| full_name | VARCHAR(200) | NOT NULL | Applicant name |
| email | VARCHAR(254) | NOT NULL | Email |
| phone | VARCHAR(20) | NOT NULL | Phone |
| date_of_birth | DATE | NOT NULL | DOB |
| address | TEXT | NOT NULL | Address |
| city | VARCHAR(100) | NOT NULL | City |
| position | VARCHAR(50) | NOT NULL | Position applied |
| experience_years | INTEGER | DEFAULT 0 | Years of experience |
| education | VARCHAR(200) | NOT NULL | Education |
| skills | TEXT | NOT NULL | Skills |
| previous_employer | VARCHAR(200) | | Previous employer |
| resume | VARCHAR(100) | NOT NULL | Resume file |
| photo | VARCHAR(100) | NOT NULL | Photo file |
| id_proof | VARCHAR(100) | | ID document |
| status | VARCHAR(20) | NOT NULL | Application status |
| admin_notes | TEXT | | Admin notes |
| created_at | DATETIME | AUTO | Created timestamp |
| updated_at | DATETIME | AUTO | Updated timestamp |

---

## 🔗 Relationship Summary

### One-to-One Relationships:
- User ↔ UserProfile

### One-to-Many Relationships:
- Category → Products
- Product → ProductImages
- Product → Reviews
- User → Carts
- Cart → CartItems
- User → Orders
- Order → OrderItems
- User → Refunds
- Refund → RefundItems
- User → Wishlists

### Many-to-One Relationships:
- Products ← Category
- CartItem → Product
- OrderItem → Product
- Review → Product, User
- Wishlist → Product, User
- Order → User, Coupon
- Refund → Order, User

---

## 📈 Data Flow Examples

### Order Creation Flow:
```
1. User adds items to Cart (cart_cart, cart_cartitem)
2. User proceeds to checkout
3. Order is created (orders_order)
4. Cart items converted to OrderItems (orders_orderitem)
5. Payment processed
6. Order status updated
7. Email confirmation sent
```

### Refund Flow:
```
1. User requests refund (orders_refund)
2. Refund items specified (orders_refunditems)
3. Admin reviews
4. Admin approves/rejects
5. Status updated
6. Email notification sent
```

---

**Database Engine**: PostgreSQL (Production) / SQLite (Development)  
**ORM**: Django ORM  
**Migrations**: Django Migrations  

**© 2024 A.P. Enterprises Multi Productions & Supplies Company**
