# Stok Takip – Django Product & Stock List

A small Django web app for tracking products and stock levels. Products are managed from the Django admin panel and listed on a page with search and category filtering.

## Screenshots
**Product list** (search, category filter, stock status)

![Product list](screenshots/product-list.jpg)

**Admin panel** (search and category filter)

![Admin panel](screenshots/admin-panel.jpg)

## Features
- **Product model:** name, category, price, stock quantity, created/updated timestamps
- **Admin panel:** add and edit products, search by name or category, filter by category, sorted by last update
- **Product list page:** search by name/category, filter by category, "In stock / Out of stock" status
- **Tests:** list, search, category filter and stock status (`python manage.py test`)

## Tech stack
Python · Django 5.2 · SQLite (Django's default database, fine for local development) · HTML/CSS (Django templates)

## Run locally
```bash
python -m venv venv
venv\Scripts\activate        # Windows  (macOS/Linux: source venv/bin/activate)
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser   # to use the admin panel
python manage.py runserver
```
- Product list: http://127.0.0.1:8000/
- Admin panel: http://127.0.0.1:8000/admin/

For anything beyond local use, set the `DJANGO_SECRET_KEY` environment variable and `DJANGO_DEBUG=0`.

## Notes
- SQLite's case-insensitive search only covers ASCII letters, so Turkish characters such as "Ç/ç" are matched case-sensitively. Switching to PostgreSQL would fix this.
