<<<<<<< HEAD
# 🛒 Grocery Store Management System API

A production-ready **Grocery Store Management System REST API** built with **Django 5** and **Django REST Framework**, following clean architecture, SOLID principles, and a service-layer pattern. Includes JWT auth with role-based access control, full catalog/cart/order/inventory management, admin dashboard & reporting, Swagger docs, Docker, and a pytest test suite (23 tests, 86% coverage).

---

## 📦 Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.12+ |
| Framework | Django 5, Django REST Framework 3.15 |
| Database | PostgreSQL 16 (SQLite supported for local/dev/test) |
| Auth | JWT via `djangorestframework-simplejwt` (with blacklist) |
| API Docs | `drf-spectacular` (OpenAPI 3 / Swagger UI / ReDoc) |
| Filtering | `django-filter` |
| Media | Pillow |
| Cache | Redis (optional, via `django-redis`) |
| Testing | Pytest + `pytest-django` + `pytest-cov` |
| Containerization | Docker + Docker Compose |
| Web server (prod) | Gunicorn + WhiteNoise |

---

## 🏗️ Architecture

```
grocery_store_api/
├── config/                    # Project-level settings, URLs, WSGI/ASGI
=======
<<<<<<< HEAD
# Bookstore Management System API

A complete, production-ready REST API for a bookstore, built with **Django REST Framework** and **PostgreSQL**. It supports JWT authentication, role-based access control (Admin / Customer), full book and order management with automatic inventory tracking, search, filtering, pagination, Swagger/Redoc documentation, and bonus features like reviews, ratings, and wishlists.

## Tech Stack

| Concern              | Technology                          |
|----------------------|--------------------------------------|
| Backend              | Python 3.13+, Django 5, DRF          |
| Database             | PostgreSQL                           |
| Auth                 | JWT (SimpleJWT) + refresh + blacklist |
| Docs                 | drf-spectacular (Swagger & Redoc)    |
| Filtering            | django-filter                        |
| Config               | python-decouple (.env)               |
| Testing              | Django `TestCase` / DRF `APIClient` / pytest |

## Folder Structure

```
bookstore_project/
├── manage.py
├── requirements.txt
├── pytest.ini
├── .env.example
├── .gitignore
├── README.md
├── bookstore/              # Project settings, root urls, wsgi/asgi
>>>>>>> 1210b5f83a2ee19954d376415b611a80608cea7f
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
<<<<<<< HEAD
├── apps/
│   ├── common/                 # Shared base models, pagination, permissions, exceptions, utils
│   ├── authentication/         # Custom User model, JWT auth, registration, profile, password flows
│   ├── categories/              # Category CRUD (nested/parent categories)
│   ├── products/                # Grocery items: CRUD, search, filter, low-stock & expiry alerts
│   ├── cart/                    # Per-customer cart & cart items
│   ├── wishlist/                # Customer wishlists
│   ├── orders/                  # Order placement, status transitions, order history
│   ├── inventory/                # Stock tracking, adjustment, audit log, reports
│   ├── staff/                    # Admin/Delivery staff account management & delivery assignment
│   ├── dashboard/                # Admin dashboard summary metrics
│   └── reports/                  # Sales, revenue, customer & inventory reports
├── media/                     # Uploaded images (products, categories, profile pictures)
├── postman/                   # Postman collection
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .env.example
├── pytest.ini
└── manage.py
```

Every app follows the same consistent file layout:

| File | Responsibility |
|---|---|
| `models.py` | Database schema (UUID PKs, timestamps, indexes) |
| `serializers.py` | Request/response validation & shaping |
| `services.py` | Business logic (kept OUT of views for reuse & testability) |
| `views.py` | Thin controllers — delegate to serializers/services |
| `urls.py` | Routing |
| `permissions.py` | Role-based access rules |
| `filters.py` | Search/filter/sort support |
| `admin.py` | Django admin registration |
| `signals.py` | Side-effects (e.g. auto-creating an Inventory row for a new Product) |
| `validators.py` | Reusable field-level validation |
| `tests.py` | Pytest test cases |

---

## 🔐 Authentication & Roles

JWT-based auth (access + refresh tokens, refresh rotation, blacklist-on-logout).

**Roles:** `ADMIN`, `CUSTOMER`, `DELIVERY_STAFF`

| Endpoint | Method | Access |
|---|---|---|
| `/api/v1/auth/register/customer/` | POST | Public |
| `/api/v1/auth/register/admin/` | POST | Admin only |
| `/api/v1/auth/login/` | POST | Public |
| `/api/v1/auth/logout/` | POST | Authenticated |
| `/api/v1/auth/token/refresh/` | POST | Public (valid refresh token) |
| `/api/v1/auth/profile/` | GET/PUT/PATCH | Authenticated (self) |
| `/api/v1/auth/change-password/` | POST | Authenticated |
| `/api/v1/auth/forgot-password/` | POST | Public (sends OTP email) |
| `/api/v1/auth/reset-password/` | POST | Public (with valid OTP) |

---

## 📚 Full API Reference (v1, prefix `/api/v1/`)

| Module | Base Path | Notes |
|---|---|---|
| Categories | `/categories/` | Full CRUD (admin write, everyone read); nested parent categories |
| Products | `/products/` | CRUD + `/low-stock/`, `/expiring-soon/`, `/out-of-stock/` |
| Cart | `/cart/` | `/add/`, `/items/{id}/`, `/items/{id}/remove/`, `/clear/` |
| Wishlist | `/wishlist/` | List/add/remove |
| Orders | `/orders/` | `/place/`, `/{id}/status/` (admin), `/{id}/assign-delivery/` (admin), `/{id}/cancel/` |
| Inventory | `/inventory/` | `/{id}/adjust-stock/`, `/history/`, `/low-stock-report/`, `/out-of-stock-report/` |
| Staff | `/staff/`, `/staff/assignments/` | Admin/Delivery account & delivery-assignment CRUD |
| Dashboard | `/dashboard/summary/` | Admin KPI snapshot |
| Reports | `/reports/sales/daily/`, `/sales/monthly/`, `/products/top-selling/`, `/revenue/`, `/customers/`, `/inventory/` | Admin only |

Interactive documentation:
- Swagger UI → `/api/docs/`
- ReDoc → `/api/redoc/`
- Raw OpenAPI schema → `/api/schema/`

---

## ⚙️ Local Setup (without Docker)

### 1. Clone & create a virtual environment
```bash
python3.12 -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
```

### 2. Install dependencies
=======
├── accounts/               # Auth: register, login, JWT, profile, password change
│   ├── models.py           # Custom User model (email login, role field)
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py
├── books/                  # Books, Reviews, Wishlist (bonus)
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── filters.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py
├── orders/                 # Orders, OrderItems, inventory management
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py
├── core/                   # Shared, reusable building blocks
│   ├── pagination.py       # StandardResultsPagination
│   ├── exceptions.py       # Global exception handler (consistent JSON errors)
│   ├── permissions.py      # IsAdminRole, IsCustomerRole, IsAdminOrReadOnly, IsOwnerOrAdmin
│   └── middleware.py       # Request logging middleware
├── tests/                  # Top-level cross-app integration tests
│   └── test_integration_flow.py
├── postman/
│   └── Bookstore_API.postman_collection.json
├── media/                  # User-uploaded files (book covers, etc.)
└── static/                 # Static files
```

## 1. Installation

```bash
git clone <repo-url> bookstore_project
cd bookstore_project
```

## 2. Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

## 3. Install Requirements

>>>>>>> 1210b5f83a2ee19954d376415b611a80608cea7f
```bash
pip install -r requirements.txt
```

<<<<<<< HEAD
### 3. Configure environment
```bash
cp .env.example .env
# Edit .env with your values. For a quick start without Postgres, set:
# USE_SQLITE=True
```

### 4. Run migrations
```bash
python manage.py migrate
```

### 5. Create a superuser (bootstrap admin)
```bash
python manage.py createsuperuser
```
> Note: `createsuperuser` creates a Django superuser with `role=CUSTOMER` by default field-wise; set their role via `/admin/` (Django admin) to `ADMIN` the first time, since the `/auth/register/admin/` API endpoint requires an *existing* admin to call it.

### 6. Run the development server
=======
## 4. Database Setup (PostgreSQL)

Create a database and user:

```sql
CREATE DATABASE bookstore_db;
CREATE USER postgres WITH PASSWORD 'postgres';
GRANT ALL PRIVILEGES ON DATABASE bookstore_db TO postgres;
```

Copy the environment template and fill in your own values:

```bash
cp .env.example .env
```

`.env` keys:

```
SECRET_KEY=...
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
DB_NAME=bookstore_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
ACCESS_TOKEN_LIFETIME_MINUTES=60
REFRESH_TOKEN_LIFETIME_DAYS=7
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

## 5. Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

## 6. Create Superuser

```bash
python manage.py createsuperuser
```
(You will be asked for email, full name, and password — the custom User model has no username field.)

## 7. Run Server

>>>>>>> 1210b5f83a2ee19954d376415b611a80608cea7f
```bash
python manage.py runserver
```

<<<<<<< HEAD
API is now live at `http://localhost:8000/api/v1/` and docs at `http://localhost:8000/api/docs/`.

---

## 🐳 Docker Setup

### 1. Configure environment
```bash
cp .env.example .env
```
Make sure `USE_SQLITE=False` and the `DB_*` values match `docker-compose.yml` (defaults already do).

### 2. Build & run
```bash
docker-compose up --build
```
This will:
1. Start PostgreSQL (`db`) and Redis (`redis`)
2. Build and start the Django app (`web`), waiting for the DB health check
3. Run migrations and `collectstatic` automatically
4. Serve the API via Gunicorn on `http://localhost:8000/`

### 3. Create a superuser inside the container
```bash
docker-compose exec web python manage.py createsuperuser
```

---

## 🧪 Running Tests

Tests run against SQLite automatically (see `conftest.py` / `pytest.ini`), regardless of your `.env` database config.

```bash
pip install -r requirements.txt
python manage.py migrate           # only needed once for local sanity-check runs
pytest                              # runs all tests with coverage report
pytest apps/orders                  # run a single app's tests
pytest -k test_place_order_from_cart -v
```

Current suite: **23 tests**, ~**86% coverage** across `apps/`, covering:
- Registration, login, profile access control
- Category/Product RBAC (admin write vs customer read-only)
- Cart stock-limit validation
- Order placement (stock deduction, empty-cart rejection, ownership isolation)
- Inventory stock adjustment
- Staff account creation
- Dashboard & report admin-only access

---

## 🛡️ Security & Best Practices Implemented

- **JWT authentication** with access/refresh rotation and logout blacklisting
- **Role-based permission classes** (`IsAdmin`, `IsCustomer`, `IsDeliveryStaff`, `IsAdminOrReadOnly`, `IsOwnerOrAdmin`) reused across apps
- **Rate limiting** (scoped throttles) on login, registration, and password-reset endpoints
- **Global exception handler** returning a consistent `{success, message, errors, status_code}` envelope for validation errors, 404s, 401s, 403s, and 500s
- **UUID primary keys** everywhere (no sequential ID enumeration)
- **Soft-delete** (`is_active`) for categories & products instead of hard deletes
- **Database-level indexes** on frequently filtered/sorted fields
- **Atomic transactions** with row-level locking (`select_for_update`) on order placement to prevent race conditions on stock
- **CORS** configured via environment variable allow-list
- **Password validation** via Django's built-in validators (min length, common password, similarity checks)
- **Input validation** at the serializer layer with meaningful field-level errors

---

## 🔧 Configuration Reference (`.env`)

See `.env.example` for the full list. Key variables:

| Variable | Purpose | Default |
|---|---|---|
| `SECRET_KEY` | Django secret key | *(must be set in production)* |
| `DEBUG` | Debug mode | `False` |
| `USE_SQLITE` | Bypass Postgres for local/dev/test | `False` |
| `DB_*` | PostgreSQL connection | see `.env.example` |
| `ACCESS_TOKEN_LIFETIME_MIN` / `REFRESH_TOKEN_LIFETIME_DAYS` | JWT lifetimes | `60` / `7` |
| `CORS_ALLOWED_ORIGINS` | Comma-separated allowed origins | `http://localhost:3000` |
| `EMAIL_*` | SMTP settings for password-reset OTP emails | console backend by default |
| `LOW_STOCK_THRESHOLD` | Qty at/below which a product is "low stock" | `10` |
| `EXPIRY_ALERT_DAYS` | Days-to-expiry that triggers an alert | `7` |
| `DEFAULT_TAX_PERCENT` | Tax % applied at checkout | `5.0` |

---

## 📬 Postman Collection

Import `postman/grocery_store_api.postman_collection.json` into Postman. Set a `base_url` variable (default `http://localhost:8000/api/v1`), and after logging in via the **Login** request, copy the returned `access`/`refresh` tokens into your environment's `access_token` / `refresh_token` variables (or wire up a Postman test script to do this automatically).

---

## 🚀 Deployment Notes

- Set `DEBUG=False` and a strong random `SECRET_KEY` in production.
- Run behind a reverse proxy (Nginx/Traefik) that terminates TLS and forwards to Gunicorn.
- Static files are served via WhiteNoise (`collectstatic` runs automatically in `docker-compose.yml`); media files should be moved to object storage (S3/GCS) for a multi-instance deployment — swap `Pillow`'s local `ImageField` storage backend accordingly.
- Point `REDIS_URL` at a managed Redis instance for cache/session storage at scale.
- Configure a scheduled job (cron / Celery beat) to run `python manage.py check_alerts` for low-stock and expiry notifications.
- Enable Postgres connection pooling (e.g. PgBouncer) under real load.

---

## 📄 License

Provided as-is for internal / educational use — adapt freely for your own grocery store platform.
=======
API base URL: `http://127.0.0.1:8000/api/v1/`
Admin panel: `http://127.0.0.1:8000/admin/`

## 8. Swagger / Redoc

| Doc            | URL                          |
|----------------|-------------------------------|
| OpenAPI schema | `/api/schema/`                |
| Swagger UI     | `/api/docs/`                  |
| Redoc          | `/api/redoc/`                 |

## JWT Usage

1. **Register**: `POST /api/v1/auth/register/`
2. **Login**: `POST /api/v1/auth/login/` → returns `access` + `refresh` tokens
3. Send `Authorization: Bearer <access_token>` on every protected request
4. **Refresh**: `POST /api/v1/auth/refresh/` with `{"refresh": "<token>"}`
5. **Logout**: `POST /api/v1/auth/logout/` with `{"refresh": "<token>"}` — blacklists the token

## API Examples

### Register
```bash
curl -X POST http://127.0.0.1:8000/api/v1/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"full_name":"Jane Doe","email":"jane@example.com","password":"StrongPass123","password2":"StrongPass123"}'
```

### Login
```bash
curl -X POST http://127.0.0.1:8000/api/v1/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"email":"jane@example.com","password":"StrongPass123"}'
```

### List / search books
```bash
curl "http://127.0.0.1:8000/api/v1/books/?search=python&ordering=price" \
  -H "Authorization: Bearer <access_token>"
```

### Create a book (Admin only)
```bash
curl -X POST http://127.0.0.1:8000/api/v1/books/ \
  -H "Authorization: Bearer <admin_access_token>" \
  -H "Content-Type: application/json" \
  -d '{"title":"Fluent Python","author":"Luciano Ramalho","genre":"Programming","isbn":"9781492056355","price":"55.00","stock_quantity":5}'
```

### Place an order (Customer)
```bash
curl -X POST http://127.0.0.1:8000/api/v1/orders/ \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{"shipping_address":"221B Baker Street","items":[{"book":1,"quantity":2}]}'
```

### Update order status (Admin only)
```bash
curl -X PATCH http://127.0.0.1:8000/api/v1/orders/1/ \
  -H "Authorization: Bearer <admin_access_token>" \
  -H "Content-Type: application/json" \
  -d '{"status":"SHIPPED"}'
```

## Key Endpoints

| Method | Endpoint                              | Description                          | Access        |
|--------|----------------------------------------|---------------------------------------|----------------|
| POST   | `/api/v1/auth/register/`               | Register                              | Public         |
| POST   | `/api/v1/auth/login/`                  | Login (JWT)                           | Public         |
| POST   | `/api/v1/auth/refresh/`                | Refresh access token                  | Public         |
| POST   | `/api/v1/auth/logout/`                 | Logout (blacklist token)              | Authenticated  |
| GET/PUT| `/api/v1/auth/profile/`                | View / update profile                 | Authenticated  |
| PUT    | `/api/v1/auth/change-password/`        | Change password                       | Authenticated  |
| GET    | `/api/v1/books/`                       | List / search / filter books          | Authenticated  |
| POST   | `/api/v1/books/`                       | Create book                           | Admin          |
| PUT/PATCH/DELETE | `/api/v1/books/{id}/`        | Update / delete book                  | Admin          |
| GET    | `/api/v1/books/recently-added/`        | Books added in last 30 days           | Authenticated  |
| GET    | `/api/v1/books/{id}/reviews/`          | Reviews for a book                    | Authenticated  |
| GET/POST | `/api/v1/books/reviews/`             | List / create reviews                 | Authenticated  |
| GET/POST | `/api/v1/books/wishlist/`            | View / add to wishlist                | Authenticated  |
| GET    | `/api/v1/orders/`                      | List orders (own / all for admin)     | Authenticated  |
| POST   | `/api/v1/orders/`                      | Place an order                        | Customer       |
| GET    | `/api/v1/orders/history/`              | Own order history                     | Customer       |
| PATCH  | `/api/v1/orders/{id}/`                 | Update order/payment status           | Admin          |
| DELETE | `/api/v1/orders/{id}/`                 | Cancel (customer) / delete (admin)    | Authenticated  |

## Running Tests

```bash
# Django test runner
python manage.py test

# pytest
pytest
```

## Postman Collection

Import `postman/Bookstore_API.postman_collection.json` into Postman. It includes every endpoint above with example bodies, and uses a collection variable `{{access_token}}` / `{{refresh_token}}` automatically populated by the Login request's test script.

## Notes on Design Decisions

- **Custom User model** (`accounts.User`) uses email as the login field (no username) and a `role` field (`ADMIN` / `CUSTOMER`).
- **Inventory management**: placing an order atomically decrements `stock_quantity`; `Book.save()` automatically flips `is_available` to `False` once stock reaches zero.
- **Global exception handler** (`core/exceptions.py`) returns a consistent JSON envelope for all 400/401/403/404/429/500 errors.
- **Throttling**: scoped rate limits for `auth`, `books`, and `orders` endpoints (see `REST_FRAMEWORK['DEFAULT_THROTTLE_RATES']` in settings).
- **Logging**: all requests are logged (console + rotating file in `logs/bookstore.log`) via `core/middleware.py`.
=======
# 💼 6-Month Python Internship Projects

## 📌 Overview

This repository contains projects and tasks completed during my **6-month internship** in Python development.

The internship focuses on improving skills in:
- Python Programming
- Web Development (Flask)
- Database Handling
- Software Testing Basics

---

## 🛠 Technologies Used

- Python
- Flask
- HTML, CSS, JavaScript
- SQLite
- Git & GitHub

---

## 📂 Projects Included

### 1️⃣ Contact Book Application
- Add, view, and search contacts
- File handling using Python

### 2️⃣ Online Feedback Collector
- User feedback form
- Admin dashboard
- Database integration

---

## ▶️ How to Run

1. Clone the repository:
https://github.com/mansiKhule2331/python-intership.git


2. Go to project folder:
cd python-internship

3. Run Python file:python app.py

---

## 📈 Learning Outcomes

- Improved Python fundamentals
- Built real-world projects
- Learned basic software testing
- Understood full-stack development basics

---

## 👩‍💻 Author

Mansi Khule  
Python Developer  

---

## ⭐ Note

This repository is part of my internship learning journey.
>>>>>>> d8b3b83102cddc63d43bba686f5b793f9ff51853
>>>>>>> 1210b5f83a2ee19954d376415b611a80608cea7f
