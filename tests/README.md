# Tests

Per-app tests live alongside each app in `apps/<app_name>/tests.py` (Django/pytest convention),
which keeps business logic and its tests co-located. This top-level `tests/` folder is reserved
for project-wide integration tests (e.g. full checkout-flow smoke tests spanning multiple apps)
as the suite grows.

Run the full suite with:
```bash
pytest
```
