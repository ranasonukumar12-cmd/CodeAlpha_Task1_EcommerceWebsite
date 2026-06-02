# Task 1: E-Commerce Store — CodeAlpha Internship

## Tech Stack
- **Backend**: Django 4.2+
- **Database**: MySQL 8
- **Frontend**: Django Templates + Bootstrap 5

## Features
- Product listings with categories
- Product detail page
- Shopping cart (add/remove items)
- Order placement & order history
- User registration & login
- User profile management
- Django Admin panel

## Setup Instructions

### 1. Create MySQL Database
```sql
CREATE DATABASE ecommerce_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 2. Configure Database
Edit `ecommerce_project/settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'ecommerce_db',
        'USER': 'root',
        'PASSWORD': 'your_mysql_password',  # <-- Change this
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser
```bash
python manage.py createsuperuser
```

### 6. Run Server
```bash
python manage.py runserver
```

### 7. Access
- Site: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

## Add Products
Go to Admin panel → Add Categories → Add Products
