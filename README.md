# Product Service — ShopFlow

> Product catalog, categories, and stock management.

## Overview

This microservice owns everything related to **products** — CRUD operations, category management, stock tracking, and soft deletes. The **Order Service** calls this service to reduce stock when an order is placed.

**Tech stack:** FastAPI · PostgreSQL · Docker · SQLAlchemy

---

## API Endpoints

### Products

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/products/` | Create product |
| GET | `/api/products/` | List products (filter by category, stock) |
| GET | `/api/products/{id}` | Get single product |
| PATCH | `/api/products/{id}` | Update product fields |
| DELETE | `/api/products/{id}` | Soft delete product |
| PATCH | `/api/products/{id}/stock` | Update stock (used by Order Service) |

### Categories

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/categories/` | Create category |
| GET | `/api/categories/` | List all categories |

---

## Request / Response Examples

### Create Category
```bash
curl -X POST http://localhost:8002/api/categories/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Electronics", "slug": "electronics"}'
```

### Create Product
```bash
curl -X POST http://localhost:8002/api/products/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Wireless Headphones",
    "description": "Noise cancelling, 30hr battery",
    "price": 2999.99,
    "stock": 50,
    "category_id": 1
  }'
```

### List Products (with filters)
```bash
# All products
curl http://localhost:8002/api/products/

# Filter by category
curl "http://localhost:8002/api/products/?category_id=1"

# Only in-stock products
curl "http://localhost:8002/api/products/?in_stock=true"
```

### Reduce Stock (called by Order Service)
```bash
# quantity=-5 means reduce stock by 5
curl -X PATCH "http://localhost:8002/api/products/1/stock?quantity=-5"
```

---

## Project Structure

```
product-service/
├── app/
│   ├── __init__.py
│   ├── main.py        # FastAPI app + router registration
│   ├── database.py    # SQLAlchemy engine & session
│   ├── models.py      # Product + Category ORM models
│   ├── schemas.py     # Pydantic schemas (Create/Update/Response)
│   └── routes.py      # All route handlers
├── Dockerfile         # Multi-stage build
├── docker-compose.yml # product-service + product-db
├── Jenkinsfile
├── requirements.txt
├── .env.example
└── README.md
```

---

## Environment Variables

| Variable | Description |
|----------|-------------|
| `DATABASE_URL` | PostgreSQL connection string |

---

## Running Locally

```bash
# Start service + database
docker compose up -d --build

# Check running containers
docker compose ps

# Logs
docker compose logs -f product-service

# Health check
curl http://localhost:8002/health

# Swagger docs
# http://localhost:8002/docs
```

---

## Port Reference

| Container | Host Port | Notes |
|-----------|-----------|-------|
| product-service | 8002 | API |
| product-db | 5434 | Postgres (5433 used by user-service) |

---

## Service Communication

Order Service stock reduce karne ke liye ye call karega:
```
PATCH http://product-service:8002/api/products/{id}/stock?quantity=-N
```
Ye tabhi kaam karega jab dono services ek hi `shopflow-network` pe hoon.

---

## Design Decisions

- **Soft delete** — Products `is_active=False` ho jaate hain, physically delete nahi hote (order history protect karne ke liye)
- **Stock endpoint alag** — `/stock` alag endpoint hai taaki Order Service sirf stock touch kare, poora product update na kar sake
- **Per-service DB** — Product service ka apna `productdb` hai, user-service ka `userdb` — microservices principle
