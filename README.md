# StreetServe - Restaurant Management System

StreetServe is a production-ready, lightweight Restaurant Management System built with Django. It features a unique QR code-based table ordering system designed for street food stalls, small restaurants, and cafés.

## Features
- **QR Code Table Ordering**: Customers scan a table-specific QR code to access the menu and place orders.
- **Session-Based Security**: Orders are protected by a 15-minute session to prevent fake or unauthorized orders.
- **Single-Page Ordering**: A modern, responsive UI where customers can select items and see a live summary.
- **Admin Dashboard**: Full CRUD for menu items and tables, and real-time order management.
- **Email Notifications**: Automatic email alerts to the admin when a new order is placed.

## Tech Stack
- **Backend**: Django 5.x
- **Frontend**: HTML5, CSS3 (Bootstrap 5), JavaScript
- **Database**: SQLite
- **Security**: Django Sessions

## Setup Instructions
1. **Extract the project**:
   ```bash
   unzip StreetServe.zip
   cd StreetServe
   ```
2. **Install dependencies**:
   ```bash
   pip install django Pillow
   ```
3. **Run migrations**:
   ```bash
   python manage.py migrate
   ```
4. **Create a superuser**:
   ```bash
   python manage.py createsuperuser
   ```
5. **Start the server**:
   ```bash
   python manage.py runserver
   ```

## How to Use QR Ordering
1. Add a Table in the Admin panel (e.g., Table 1 with ID 1).
2. The QR code URL for that table will be: `http://127.0.0.1:8000/order/table/1/`.
3. Scanning this URL will start a session and redirect the customer to the order page.

## Admin Credentials
- **Username**: admin
- **Password**: admin123 (if created via script)
