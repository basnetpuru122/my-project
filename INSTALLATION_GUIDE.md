# APMC E-Commerce Website - Installation & Deployment Guide

## A.P. Enterprises Multi Productions & Supplies Company

### Complete Professional E-Commerce Solution

---

## Table of Contents

1. [System Requirements](#system-requirements)
2. [Installation Steps](#installation-steps)
3. [Database Configuration](#database-configuration)
4. [Email Configuration](#email-configuration)
5. [Payment Gateway Setup](#payment-gateway-setup)
6. [Running the Application](#running-the-application)
7. [Creating Admin User](#creating-admin-user)
8. [Production Deployment](#production-deployment)

---

## System Requirements

### Minimum Requirements:
- Python 3.10 or higher
- Django 5.2.8
- 2GB RAM
- 10GB Storage
- PostgreSQL 13+ (Production) / SQLite (Development)

### Recommended:
- Python 3.11+
- PostgreSQL 15+
- 4GB+ RAM
- Nginx/Apache Web Server
- SSL Certificate for HTTPS

---

## Installation Steps

### 1. Clone/Download the Project

```bash
cd c:\my project
# Or extract the ZIP file to your preferred location
```

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

**Required Packages:**
- Django==5.2.8
- djangorestframework==3.14.0
- Pillow (Image processing)
- django-crispy-forms & crispy-bootstrap4 (Forms)
- django-cleanup (Automatic file cleanup)
- stripe (Payment processing)
- reportlab (PDF generation)
- python-decouple (Configuration management)

### 3. Environment Configuration

Create a `.env` file in the project root (optional, for production):

```env
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com

# Database (PostgreSQL for Production)
DB_ENGINE=django.db.backends.postgresql
DB_NAME=apmc_ecommerce
DB_USER=your_db_user
DB_PASSWORD=your_db_password
DB_HOST=localhost
DB_PORT=5432

# Email Configuration
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=mail.apmc.com.np
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=info@apmc.com.np
EMAIL_HOST_PASSWORD=your_email_password

# Payment Gateways
STRIPE_PUBLIC_KEY=pk_live_xxxxx
STRIPE_SECRET_KEY=sk_live_xxxxx
ESEWA_MERCHANT_CODE=your_merchant_code
KHALTI_PUBLIC_KEY=your_public_key
KHALTI_SECRET_KEY=your_secret_key
```

### 4. Database Migrations

```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate
```

### 5. Collect Static Files

```bash
python manage.py collectstatic
```

---

## Database Configuration

### Using SQLite (Development)

SQLite is configured by default. No additional setup required.

### Using PostgreSQL (Production Recommended)

1. Install PostgreSQL:
   - Download from https://www.postgresql.org/download/
   - Install and remember your password

2. Create Database:
```sql
CREATE DATABASE apmc_ecommerce;
CREATE USER apmc_user WITH PASSWORD 'strong_password';
GRANT ALL PRIVILEGES ON DATABASE apmc_ecommerce TO apmc_user;
```

3. Update `settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'apmc_ecommerce',
        'USER': 'apmc_user',
        'PASSWORD': 'strong_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

4. Install psycopg2:
```bash
pip install psycopg2-binary
```

---

## Email Configuration

### Company Email Accounts (apmc.com.np)

The system is configured to use 6 official company email accounts:

1. **info@apmc.com.np** - General inquiries & order confirmations
2. **admin@apmc.com.np** - Admin notifications
3. **support@apmc.com.np** - Customer support tickets
4. **sales@apmc.com.np** - Sales inquiries
5. **hr@apmc.com.np** - Manpower applications
6. **billing@apmc.com.np** - Billing & refund notifications

### SMTP Configuration Steps:

1. **Access cPanel/Email Control Panel** for apmc.com.np domain

2. **Create Email Accounts:**
   - Go to Email Accounts section
   - Create all 6 email addresses listed above
   - Set strong passwords

3. **Get SMTP Settings:**
   - Server: mail.apmc.com.np
   - Port: 587 (TLS) or 465 (SSL)
   - Authentication: Required
   - Username: full email address
   - Password: email password

4. **Update settings.py:**
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'mail.apmc.com.np'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'info@apmc.com.np'
EMAIL_HOST_PASSWORD = 'your_password_here'
```

5. **Test Email Configuration:**
```bash
python manage.py shell
>>> from django.core.mail import send_mail
>>> send_mail('Test', 'Testing email', 'info@apmc.com.np', ['test@example.com'])
```

### Email Usage:

- **Order Confirmation**: Uses info@apmc.com.np
- **Password Reset**: Uses support@apmc.com.np
- **Refund Notifications**: Uses billing@apmc.com.np
- **Manpower Applications**: Sent to hr@apmc.com.np
- **Admin Alerts**: Uses admin@apmc.com.np

---

## Payment Gateway Setup

### 1. eSewa Integration (Nepal)

1. Register at: https://esewa.com.np/
2. Apply for merchant account
3. Obtain Merchant Code
4. Update in settings:
```python
ESEWA_MERCHANT_CODE = 'your_merchant_code'
```

**Test Credentials:**
- Use eSewa's sandbox for testing
- Merchant Code: EPAYTEST

### 2. Khalti Integration (Nepal)

1. Register at: https://khalti.com/
2. Create merchant account
3. Get API keys from dashboard
4. Update settings:
```python
KHALTI_PUBLIC_KEY = 'your_public_key'
KHALTI_SECRET_KEY = 'your_secret_key'
```

### 3. ConnectIPS (Nepal Banking)

1. Contact your bank for ConnectIPS merchant setup
2. Obtain Merchant ID and App ID
3. Configure in settings

### 4. Stripe (International)

1. Register at: https://stripe.com/
2. Get API keys from Dashboard
3. Update settings:
```python
STRIPE_PUBLIC_KEY = 'pk_live_xxxxx'
STRIPE_SECRET_KEY = 'sk_live_xxxxx'
```

**Test Mode:**
- Use test API keys for development
- Test card: 4242 4242 4242 4242

### 5. Cash on Delivery (COD)

- No setup required
- Configured by default
- Manage in admin panel

---

## Running the Application

### Development Server

```bash
python manage.py runserver
```

Access at: http://localhost:8000
Admin panel: http://localhost:8000/admin

### Production (with Gunicorn)

```bash
pip install gunicorn
gunicorn apmc_ecommerce.wsgi:application --bind 0.0.0.0:8000
```

---

## Creating Admin User

```bash
python manage.py createsuperuser
```

Follow prompts to create:
- Username
- Email
- Password

---

## Production Deployment

### 1. Security Settings

Update in `settings.py`:
```python
DEBUG = False
ALLOWED_HOSTS = ['apmc.com.np', 'www.apmc.com.np']
SECRET_KEY = 'generate-new-secure-key'

# Security headers
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
```

### 2. Web Server Configuration (Nginx)

Create `/etc/nginx/sites-available/apmc`:

```nginx
server {
    listen 80;
    server_name apmc.com.np www.apmc.com.np;
    
    location /static/ {
        alias /path/to/staticfiles/;
    }
    
    location /media/ {
        alias /path/to/media/;
    }
    
    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### 3. SSL Certificate (Let's Encrypt)

```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d apmc.com.np -d www.apmc.com.np
```

### 4. System Service (systemd)

Create `/etc/systemd/system/apmc.service`:

```ini
[Unit]
Description=APMC E-Commerce
After=network.target

[Service]
User=www-data
WorkingDirectory=/path/to/project
ExecStart=/path/to/venv/bin/gunicorn apmc_ecommerce.wsgi:application

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl enable apmc
sudo systemctl start apmc
```

---

## Troubleshooting

### Common Issues:

1. **Module Not Found Error**
   ```bash
   pip install -r requirements.txt
   ```

2. **Database Migration Errors**
   ```bash
   python manage.py migrate --run-syncdb
   ```

3. **Static Files Not Loading**
   ```bash
   python manage.py collectstatic --clear
   ```

4. **Email Not Sending**
   - Check SMTP credentials
   - Verify firewall allows port 587/465
   - Test with telnet: `telnet mail.apmc.com.np 587`

---

## Support

For technical support:
- Email: support@apmc.com.np
- Website: http://apmc.com.np

---

**© 2024 A.P. Enterprises Multi Productions & Supplies Company**
All Rights Reserved.
