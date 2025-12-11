# APMC E-Commerce Website

## A.P. Enterprises Multi Productions & Supplies Company

### Complete Professional E-Commerce Platform

![Django](https://img.shields.io/badge/Django-5.2.8-green.svg)
![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![License](https://img.shields.io/badge/License-Proprietary-red.svg)

---

## 📋 Project Overview

A production-ready, full-featured e-commerce website built for A.P. Enterprises Multi Productions & Supplies Company using Django, PostgreSQL, and modern web technologies.

### 🌟 Key Features

#### E-Commerce Functionality
- ✅ Complete product catalog with categories
- ✅ Advanced product filtering and search
- ✅ Shopping cart with session management
- ✅ Wishlist functionality
- ✅ Secure checkout process
- ✅ Multiple payment gateway integrations
- ✅ Order tracking and history
- ✅ Refund/Return request system
- ✅ Invoice generation (PDF)
- ✅ Discount coupons and promotions

#### Business Pages
- 🏠 Home Page with banners and sliders
- ℹ️ About Us
- 📦 Import Products
- 📤 Export Products
- 🏭 Our Productions
- 🛠️ Supplies
- 👥 Manpower Services with job applications
- 📞 Contact Us with form submission

#### User Management
- 🔐 User registration and login
- 🔑 Password reset via email
- 👤 User dashboard
- 📋 Order history
- 👁️ Profile management
- 🔔 Email notifications

#### Admin Panel Features
- 📊 Comprehensive dashboard with statistics
- 📝 Full CMS for page management
- 🛍️ Product management (CRUD operations)
- 📸 Multi-image upload for products
- 📦 Order management with status tracking
- 💰 Payment tracking
- 🔄 Refund approval workflow
- 👷 Manpower application management
- 💌 Contact message management
- 👥 User management
- 🏷️ Coupon management
- 🎨 Banner/slider management

#### Payment Integration
- 💳 **eSewa** (Nepal's leading payment gateway)
- 💳 **Khalti** (Digital wallet)
- 💳 **ConnectIPS** (Bank transfers)
- 💳 **Stripe** (International cards)
- 💵 **Cash on Delivery (COD)**

#### Technical Features
- 🌐 RESTful API for all major operations
- 📱 Fully responsive design (mobile-first)
- 🔍 SEO optimized
- 🔒 Secure authentication and authorization
- 🛡️ CSRF protection
- 📧 Email system with SMTP
- 📄 PDF catalog export
- 🖼️ Image optimization
- 🗄️ Database indexing for performance

---

## 🏗️ Technology Stack

### Backend
- **Framework**: Django 5.2.8
- **API**: Django REST Framework 3.14.0
- **Database**: SQLite (Dev) / PostgreSQL (Prod)
- **Authentication**: Django Auth System
- **Task Queue**: Background tasks support

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Modern styling with Flexbox/Grid
- **JavaScript** - Vanilla JS & ES6+
- **Bootstrap 4** - Responsive framework

### Third-Party Integrations
- **Stripe** - Payment processing
- **Pillow** - Image processing
- **ReportLab** - PDF generation
- **django-crispy-forms** - Beautiful forms

---

## 📁 Project Structure

```
apmc_ecommerce/
├── accounts/               # User authentication & profiles
│   ├── models.py          # User model
│   ├── views.py           # Auth views
│   ├── urls.py            # Auth URLs
│   └── admin.py           # User admin
├── store/                 # Product catalog
│   ├── models.py          # Product, Category, Review, etc.
│   ├── views.py           # Product views
│   ├── urls.py            # Store URLs
│   └── admin.py           # Product admin
├── cart/                  # Shopping cart
│   ├── models.py          # Cart models
│   ├── views.py           # Cart operations
│   └── context_processors.py  # Cart context
├── orders/                # Order management
│   ├── models.py          # Order, Refund models
│   ├── views.py           # Checkout, payments
│   └── urls.py            # Order URLs
├── pages/                 # CMS pages
│   ├── models.py          # Page, Banner, Contact, etc.
│   ├── views.py           # Page views
│   └── admin.py           # CMS admin
├── api/                   # REST API
│   ├── serializers.py     # API serializers
│   ├── views.py           # API viewsets
│   └── urls.py            # API endpoints
├── apmc_ecommerce/        # Project settings
│   ├── settings.py        # Configuration
│   ├── urls.py            # Main URLs
│   └── wsgi.py            # WSGI config
├── static/                # Static files
│   ├── css/               # Stylesheets
│   ├── js/                # JavaScript
│   └── images/            # Images
├── media/                 # User uploads
│   ├── products/          # Product images
│   ├── banners/           # Banner images
│   └── documents/         # Documents
├── templates/             # HTML templates
├── requirements.txt       # Python dependencies
├── manage.py              # Django management
├── .env.example           # Environment variables template
├── INSTALLATION_GUIDE.md  # Installation instructions
└── API_DOCUMENTATION.md   # API reference
```

---

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run Migrations
```bash
python manage.py migrate
```

### 3. Create Superuser
```bash
python manage.py createsuperuser
```

### 4. Run Development Server
```bash
python manage.py runserver
```

### 5. Access Application
- **Website**: http://localhost:8000
- **Admin Panel**: http://localhost:8000/admin
- **API**: http://localhost:8000/api/

---

## 📧 Company Email Accounts

The system integrates with 6 official company email addresses:

| Email Account | Purpose |
|---------------|---------|
| **info@apmc.com.np** | General inquiries, order confirmations |
| **admin@apmc.com.np** | Admin notifications, system alerts |
| **support@apmc.com.np** | Customer support, help desk |
| **sales@apmc.com.np** | Sales inquiries, quotes |
| **hr@apmc.com.np** | Manpower applications, recruitment |
| **billing@apmc.com.np** | Billing, invoices, refund notifications |

### Email Configuration

Update `settings.py` with your SMTP details:

```python
EMAIL_HOST = 'mail.apmc.com.np'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'info@apmc.com.np'
EMAIL_HOST_PASSWORD = 'your_password'
```

---

## 💳 Payment Gateway Configuration

### eSewa (Nepal)
```python
ESEWA_MERCHANT_CODE = 'your_merchant_code'
```

### Khalti (Nepal)
```python
KHALTI_PUBLIC_KEY = 'your_public_key'
KHALTI_SECRET_KEY = 'your_secret_key'
```

### Stripe (International)
```python
STRIPE_PUBLIC_KEY = 'pk_live_xxxxx'
STRIPE_SECRET_KEY = 'sk_live_xxxxx'
```

### ConnectIPS (Nepal Banking)
Configure through your bank's merchant portal.

---

## 🗄️ Database Schema

### Main Models

1. **User** - Custom user with extended profile
2. **Product** - Product catalog
3. **Category** - Product categories (Import/Export/Productions/Supplies)
4. **Cart** - Shopping cart
5. **Order** - Customer orders
6. **Refund** - Refund/return requests
7. **Page** - CMS pages
8. **Banner** - Homepage sliders
9. **ContactMessage** - Contact form submissions
10. **ManpowerApplication** - Job applications

---

## 🔌 API Endpoints

### Products
- `GET /api/products/` - List products
- `GET /api/products/{id}/` - Product detail
- `GET /api/products/featured/` - Featured products
- `POST /api/products/` - Create product (Admin)

### Orders
- `GET /api/orders/` - User orders
- `POST /api/orders/{id}/update_status/` - Update status (Admin)

### Refunds
- `GET /api/refunds/` - List refunds
- `POST /api/refunds/` - Create refund request
- `POST /api/refunds/{id}/approve/` - Approve (Admin)

See [API_DOCUMENTATION.md](API_DOCUMENTATION.md) for complete reference.

---

## 📱 Responsive Design

The website is fully responsive and optimized for:
- 📱 Mobile devices (320px+)
- 💻 Tablets (768px+)
- 🖥️ Desktops (1024px+)
- 🖥️ Large screens (1440px+)

---

## 🔒 Security Features

- ✅ CSRF protection on all forms
- ✅ SQL injection prevention
- ✅ XSS protection
- ✅ Secure password hashing
- ✅ HTTPS support
- ✅ Secure session cookies
- ✅ Content Security Policy headers
- ✅ Input validation and sanitization

---

## 📊 Admin Dashboard

Access at `/admin/` with superuser credentials.

**Features:**
- Sales statistics and charts
- Recent orders overview
- Low stock alerts
- Pending refund notifications
- Unread messages count
- Quick actions for common tasks

---

## 📦 Sample Data

To populate the database with sample data:

```bash
python manage.py loaddata sample_data.json
```

Includes:
- 50+ sample products
- Product categories
- Sample orders
- Test users
- Company information

---

## 🧪 Testing

Run tests:
```bash
python manage.py test
```

Test coverage:
- Model tests
- View tests
- Form validation
- API endpoints
- Payment processing

---

## 📝 Documentation

- **[Installation Guide](INSTALLATION_GUIDE.md)** - Complete setup instructions
- **[API Documentation](API_DOCUMENTATION.md)** - REST API reference
- **[Admin Guide](ADMIN_GUIDE.md)** - Admin panel usage

---

## 🚀 Deployment

### Production Checklist

- [ ] Update `SECRET_KEY`
- [ ] Set `DEBUG = False`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Set up PostgreSQL database
- [ ] Configure email SMTP
- [ ] Set up payment gateways
- [ ] Collect static files
- [ ] Configure web server (Nginx/Apache)
- [ ] Set up SSL certificate
- [ ] Configure backup strategy

See [INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md) for detailed deployment instructions.

---

## 🛠️ Maintenance

### Regular Tasks

1. **Database Backups** (Daily)
   ```bash
   python manage.py dumpdata > backup.json
   ```

2. **Clear Sessions** (Weekly)
   ```bash
   python manage.py clearsessions
   ```

3. **Update Dependencies** (Monthly)
   ```bash
   pip list --outdated
   pip install -U package_name
   ```

---

## 📞 Support & Contact

- **Website**: http://apmc.com.np
- **Email**: support@apmc.com.np
- **Phone**: [Your phone number]
- **Address**: [Your address]

---

## 📄 License

**Proprietary Software**  
© 2024 A.P. Enterprises Multi Productions & Supplies Company  
All Rights Reserved.

This software is proprietary and confidential. Unauthorized copying, distribution, or use is strictly prohibited.

---

## 👥 Credits

**Developed for**: A.P. Enterprises Multi Productions & Supplies Company

**Technologies Used**:
- Django & Python
- PostgreSQL
- Bootstrap
- REST Framework
- Payment Gateway APIs

---

## 🔄 Version History

### Version 1.0.0 (Current)
- ✅ Initial release
- ✅ Complete e-commerce functionality
- ✅ Payment gateway integrations
- ✅ Admin panel
- ✅ REST API
- ✅ Email system
- ✅ Refund management

---

**Built with ❤️ for A.P. Enterprises Multi Productions & Supplies Company**
