# API Guide

## Base URL
All endpoints are prefixed with `/api/v1/`.

## Authentication
1. Register: `POST /auth/register/customer/`
2. Login: `POST /auth/login/` → returns `access` and `refresh` JWTs
3. Send `Authorization: Bearer <access_token>` on every subsequent request
4. When the access token expires, call `POST /auth/token/refresh/` with the `refresh` token
5. On logout, call `POST /auth/logout/` with the `refresh` token to blacklist it

## Pagination
All list endpoints are paginated (default page size: 10):
```json
{
  "success": true,
  "count": 42,
  "total_pages": 5,
  "current_page": 1,
  "page_size": 10,
  "next": "http://.../products/?page=2",
  "previous": null,
  "results": [ ... ]
}
```
Override page size with `?page_size=25` (max 100).

## Error Format
```json
{
  "success": false,
  "message": "Validation failed.",
  "errors": { "field_name": ["This field is required."] },
  "status_code": 400
}
```

## Filtering & Search examples
- `GET /products/?category=<uuid>&min_price=50&max_price=200&in_stock=true`
- `GET /products/?search=milk&ordering=-price`
- `GET /orders/?order_status=PENDING&date_from=2026-07-01&date_to=2026-07-26`

See Swagger UI at `/api/docs/` for the full, always-current, interactive reference.
