# Backend (Python + Flask)

REST API over the online `defaultdb` MySQL database, plus the
frontend pages (served from `../frontend`).

## Setup (once)

```powershell
cd C:\Users\vs961\OneDrive\Documents\html\backend
..\venv\Scripts\pip install -r requirements.txt
```

## Run

```powershell
.\run_backend.ps1
```

The script prompts for the MySQL password (hidden input) and starts
the server. Open <http://127.0.0.1:5000> — Flask serves the
frontend itself, so no extra web server is needed.

## Password handling

The password is typed at the prompt and kept only in that process's
environment variable `DB_PASSWORD` — it is **never written to any
file** and never appears in frontend code. `config.py` reads it from
the environment. If you prefer to set it yourself:

```powershell
$env:DB_PASSWORD = "your_password"   # this PowerShell session only
.\venv\Scripts\python.exe backend\app.py
```

## API

| Method | Path | Purpose |
|---|---|---|
| GET | `/` | frontend page |
| GET | `/api/health` | server + database name |
| GET | `/api/food` | menu items |
| POST | `/api/customers` | create a customer |
| POST | `/api/orders` | create an order (atomic: COMMIT/ROLLBACK) |
| GET | `/api/orders/<id>` | order with customer + food names |
| PUT | `/api/orders/<id>/status` | change status |

## Example

```powershell
Invoke-RestMethod http://127.0.0.1:5000/api/food

Invoke-RestMethod -Method Post -Uri http://127.0.0.1:5000/api/orders `
  -ContentType "application/json" `
  -Body '{"customer":{"name":"Ravi","phone":"9876543210"},
          "items":[{"item_id":1,"quantity":2},{"item_id":6,"quantity":1}]}'
```

## Notes

- `POST /api/orders` copies the current menu price into
  `order_details.unit_price` at purchase time, so later menu-price
  changes never rewrite order history.
- The whole order is written in one transaction: any failure
  (unknown item, bad quantity, unknown customer) rolls everything back.
- C++ DSA files are not involved in this phase.
