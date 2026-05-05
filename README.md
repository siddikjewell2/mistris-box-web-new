================================================================================
                    MYSTERY BOX & WHOLESALE E-COMMERCE PLATFORM
================================================================================

================================================================================
                              PROJECT OVERVIEW
================================================================================

An automated Django-based e-commerce platform with dual modules:
- Mystery Box (B2C) for retail customers
- Wholesale (B2B) for bulk purchasing

Features automated product scraping from external sites like DearBD, Alibaba, 
and Daraz.

================================================================================
                                 FEATURES
================================================================================

🎁 MYSTERY BOX MODULE (B2C)
---------------------------
- Curated surprise boxes with 10+ items
- bKash & Cash on Delivery payment
- Order tracking with printable delivery slips
- Stock management
- Admin panel with print functionality

🏭 WHOLESALE MODULE (B2B)
-------------------------
- Tiered pricing based on quantity (1-99, 100-499, 500+)
- MOQ (Minimum Order Quantity) support
- Supplier management system
- Bulk order processing
- Quote request functionality

🤖 AUTOMATION FEATURES
----------------------
- Auto Scraper: Import products from URL (DearBD, Alibaba, Daraz)
- Image Download: Automatically fetches and saves product images
- Bulk Import: CSV file support for mass product upload
- Re-scraping: Update existing products with latest data

================================================================================
                                TECH STACK
================================================================================

Category          | Technology
------------------|---------------------------
Backend           | Django 6.0, Python 3.12+
Database          | SQLite (Dev) / PostgreSQL (Production)
Frontend          | Bootstrap 5, HTML5, CSS3
Scraping          | BeautifulSoup4, Requests
Payment           | bKash API, Cash on Delivery
Version Control   | Git, GitHub

================================================================================
                                INSTALLATION
================================================================================

PREREQUISITES:
--------------
- Python 3.12 or higher
- pip package manager
- Git (optional)

STEP-BY-STEP GUIDE:
-------------------

1. Clone the repository:
   git clone https://github.com/yourusername/mystery-box-wholesale.git
   cd mystery-box-wholesale

2. Create virtual environment:
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # Mac/Linux
   python3 -m venv venv
   source venv/bin/activate

3. Install dependencies:
   pip install -r requirements.txt

4. Run migrations:
   python manage.py makemigrations
   python manage.py migrate

5. Create superuser (admin):
   python manage.py createsuperuser

6. Start development server:
   python manage.py runserver

7. Open browser:
   http://127.0.0.1:8000
   http://127.0.0.1:8000/admin

================================================================================
                            AUTO IMPORT USAGE
================================================================================

METHOD 1: ADMIN PANEL (RECOMMENDED)
------------------------------------
1. Login to admin panel: http://127.0.0.1:8000/admin
2. Navigate to Wholesale → Wholesale products
3. Click "Auto Import Product from URL"
4. Paste product URL (e.g., https://www.dearbd.com/product/...)
5. Click "Import" — everything auto-fills!

METHOD 2: CSV BULK IMPORT
-------------------------
Create products.csv file:
   url
   https://www.dearbd.com/product/1
   https://www.dearbd.com/product/2
   https://www.dearbd.com/product/3

Run import command:
   python manage.py import_products products.csv

METHOD 3: DJANGO SHELL
----------------------
   from wholesale.utils.scraper import scrape_product_data
   data = scrape_product_data("https://www.dearbd.com/product/...")
   print(data)

================================================================================
                            PROJECT STRUCTURE
================================================================================

mystery-box-wholesale/
│
├── manage.py
├── requirements.txt
├── db.sqlite3
│
├── mystery_ecommerce/           # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── boxes/                       # Mystery Box B2C module
│   ├── models.py
│   ├── views.py
│   ├── admin.py
│   ├── urls.py
│   ├── forms.py
│   └── templates/boxes/
│
├── wholesale/                   # Wholesale B2B module
│   ├── models.py
│   ├── views.py
│   ├── admin.py
│   ├── urls.py
│   ├── forms.py
│   ├── utils/
│   │   ├── __init__.py
│   │   └── scraper.py          # Auto product scraper
│   └── management/commands/
│       ├── __init__.py
│       └── import_products.py
│
├── templates/                   # Global templates
│   ├── base.html
│   └── wholesale/
│
├── static/                      # Static files (CSS, JS)
├── media/                       # Uploaded images
│   └── wholesale_products/
│
└── venv/                        # Virtual environment

================================================================================
                                API ENDPOINTS
================================================================================

Endpoint                           | Method | Description
-----------------------------------|--------|----------------------------
/                                  | GET    | Mystery Box home page
/wholesale/                        | GET    | Wholesale home page
/wholesale/products/               | GET    | List all wholesale products
/wholesale/product/<slug>/         | GET    | Product detail page
/wholesale/checkout/               | POST   | Place wholesale order
/admin/                            | GET    | Django admin panel

================================================================================
                           KNOWN ISSUES & SOLUTIONS
================================================================================

Issue                              | Solution
-----------------------------------|----------------------------------------
Images not showing                 | Run: python manage.py collectstatic
Scraping fails                     | Update BeautifulSoup4: pip install --upgrade beautifulsoup4
Database locked                    | Close all connections and run migrate
venv not activating (Windows)      | Run: Set-ExecutionPolicy RemoteSigned -Scope CurrentUser

================================================================================
                                CONTRIBUTING
================================================================================

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create feature branch (git checkout -b feature/amazing)
3. Commit changes (git commit -m 'Add amazing feature')
4. Push to branch (git push origin feature/amazing)
5. Open Pull Request

DEVELOPMENT GUIDELINES:
-----------------------
- Follow PEP 8 style guide
- Write meaningful commit messages
- Update documentation when needed
- Add tests for new features

================================================================================
                                  LICENSE
================================================================================

MIT License

Copyright (c) 2024 Md Abu Bokar Siddik

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files...

================================================================================
                                  CONTACT
================================================================================

Author: Md Abu Bokar Siddik
Email: siddik2@gmail.com
GitHub: @siddik-dev
Facebook: ================================================================================
                    MYSTERY BOX & WHOLESALE E-COMMERCE PLATFORM
================================================================================

================================================================================
                              PROJECT OVERVIEW
================================================================================

An automated Django-based e-commerce platform with dual modules:
- Mystery Box (B2C) for retail customers
- Wholesale (B2B) for bulk purchasing

Features automated product scraping from external sites like DearBD, Alibaba, 
and Daraz.

================================================================================
                                 FEATURES
================================================================================

🎁 MYSTERY BOX MODULE (B2C)
---------------------------
- Curated surprise boxes with 10+ items
- bKash & Cash on Delivery payment
- Order tracking with printable delivery slips
- Stock management
- Admin panel with print functionality

🏭 WHOLESALE MODULE (B2B)
-------------------------
- Tiered pricing based on quantity (1-99, 100-499, 500+)
- MOQ (Minimum Order Quantity) support
- Supplier management system
- Bulk order processing
- Quote request functionality

🤖 AUTOMATION FEATURES
----------------------
- Auto Scraper: Import products from URL (DearBD, Alibaba, Daraz)
- Image Download: Automatically fetches and saves product images
- Bulk Import: CSV file support for mass product upload
- Re-scraping: Update existing products with latest data

================================================================================
                                TECH STACK
================================================================================

Category          | Technology
------------------|---------------------------
Backend           | Django 6.0, Python 3.12+
Database          | SQLite (Dev) / PostgreSQL (Production)
Frontend          | Bootstrap 5, HTML5, CSS3
Scraping          | BeautifulSoup4, Requests
Payment           | bKash API, Cash on Delivery
Version Control   | Git, GitHub

================================================================================
                                INSTALLATION
================================================================================

PREREQUISITES:
--------------
- Python 3.12 or higher
- pip package manager
- Git (optional)

STEP-BY-STEP GUIDE:
-------------------

1. Clone the repository:
   git clone https://github.com/yourusername/mystery-box-wholesale.git
   cd mystery-box-wholesale

2. Create virtual environment:
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # Mac/Linux
   python3 -m venv venv
   source venv/bin/activate

3. Install dependencies:
   pip install -r requirements.txt

4. Run migrations:
   python manage.py makemigrations
   python manage.py migrate

5. Create superuser (admin):
   python manage.py createsuperuser

6. Start development server:
   python manage.py runserver

7. Open browser:
   http://127.0.0.1:8000
   http://127.0.0.1:8000/admin

================================================================================
                            AUTO IMPORT USAGE
================================================================================

METHOD 1: ADMIN PANEL (RECOMMENDED)
------------------------------------
1. Login to admin panel: http://127.0.0.1:8000/admin
2. Navigate to Wholesale → Wholesale products
3. Click "Auto Import Product from URL"
4. Paste product URL (e.g., https://www.dearbd.com/product/...)
5. Click "Import" — everything auto-fills!

METHOD 2: CSV BULK IMPORT
-------------------------
Create products.csv file:
   url
   https://www.dearbd.com/product/1
   https://www.dearbd.com/product/2
   https://www.dearbd.com/product/3

Run import command:
   python manage.py import_products products.csv

METHOD 3: DJANGO SHELL
----------------------
   from wholesale.utils.scraper import scrape_product_data
   data = scrape_product_data("https://www.dearbd.com/product/...")
   print(data)

================================================================================
                            PROJECT STRUCTURE
================================================================================

mystery-box-wholesale/
│
├── manage.py
├── requirements.txt
├── db.sqlite3
│
├── mystery_ecommerce/           # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── boxes/                       # Mystery Box B2C module
│   ├── models.py
│   ├── views.py
│   ├── admin.py
│   ├── urls.py
│   ├── forms.py
│   └── templates/boxes/
│
├── wholesale/                   # Wholesale B2B module
│   ├── models.py
│   ├── views.py
│   ├── admin.py
│   ├── urls.py
│   ├── forms.py
│   ├── utils/
│   │   ├── __init__.py
│   │   └── scraper.py          # Auto product scraper
│   └── management/commands/
│       ├── __init__.py
│       └── import_products.py
│
├── templates/                   # Global templates
│   ├── base.html
│   └── wholesale/
│
├── static/                      # Static files (CSS, JS)
├── media/                       # Uploaded images
│   └── wholesale_products/
│
└── venv/                        # Virtual environment

================================================================================
                                API ENDPOINTS
================================================================================

Endpoint                           | Method | Description
-----------------------------------|--------|----------------------------
/                                  | GET    | Mystery Box home page
/wholesale/                        | GET    | Wholesale home page
/wholesale/products/               | GET    | List all wholesale products
/wholesale/product/<slug>/         | GET    | Product detail page
/wholesale/checkout/               | POST   | Place wholesale order
/admin/                            | GET    | Django admin panel

================================================================================
                           KNOWN ISSUES & SOLUTIONS
================================================================================

Issue                              | Solution
-----------------------------------|----------------------------------------
Images not showing                 | Run: python manage.py collectstatic
Scraping fails                     | Update BeautifulSoup4: pip install --upgrade beautifulsoup4
Database locked                    | Close all connections and run migrate
venv not activating (Windows)      | Run: Set-ExecutionPolicy RemoteSigned -Scope CurrentUser

================================================================================
                                CONTRIBUTING
================================================================================

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create feature branch (git checkout -b feature/amazing)
3. Commit changes (git commit -m 'Add amazing feature')
4. Push to branch (git push origin feature/amazing)
5. Open Pull Request

DEVELOPMENT GUIDELINES:
-----------------------
- Follow PEP 8 style guide
- Write meaningful commit messages
- Update documentation when needed
- Add tests for new features

================================================================================
                                  LICENSE
================================================================================

MIT License

Copyright (c) 2024 Md Abu Bokar Siddik

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files...

================================================================================
                                  CONTACT
================================================================================

Author: Md Abu Bokar Siddik
Email: siddik2@gmail.com
GitHub: [@siddik-dev](https://github.com/siddikjewell2/)
Facebook:[ /siddik](https://www.facebook.com/siddik.jewell)

================================================================================
                              SHOW YOUR SUPPORT
================================================================================

If this project helped you or you like it, please give it a ⭐ on GitHub!

================================================================================
                                 ROADMAP
================================================================================

- [ ] Add payment gateway integration (SSLCommerz)
- [ ] Implement email notifications
- [ ] Add product variants (size, color)
- [ ] Create customer dashboard
- [ ] Add multi-language support
- [ ] Deploy on cloud (AWS/Heroku)

================================================================================
                           Made with ❤️ in Bangladesh
================================================================================

================================================================================
                              SHOW YOUR SUPPORT
================================================================================

If this project helped you or you like it, please give it a ⭐ on GitHub!

================================================================================
                                 ROADMAP
================================================================================

- [ ] Add payment gateway integration (SSLCommerz)
- [ ] Implement email notifications
- [ ] Add product variants (size, color)
- [ ] Create customer dashboard
- [ ] Add multi-language support
- [ ] Deploy on cloud (AWS/Heroku)

================================================================================
                           Made with ❤️ in Bangladesh
================================================================================
