# Customer Intelligence & Churn Prediction Platform

A platform for understanding customers and predicting which of them are likely to leave (churn). It is built one phase at a time.

## Status

**Phase 1 (complete):** project setup and a basic FastAPI backend.

**Phase 2 (complete):** Customer CRUD API.

**Phase 3 (complete):** Customers are stored permanently in PostgreSQL.

Machine learning and dashboard features are not implemented yet.

## Tech stack

- Python, FastAPI, PostgreSQL, SQLAlchemy (in use)
- Scikit-learn, Streamlit (planned)

## Project structure

| Path | Purpose |
| --- | --- |
| `backend/app/` | FastAPI application |
| `ml/` | Data, notebooks, preprocessing, training and saved models |
| `dashboard/` | Streamlit dashboard (planned) |
| `tests/` | Automated tests (planned) |

## Setup (Windows PowerShell)

From the project root:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r backend\requirements.txt
```

## Database

Create a PostgreSQL database named `customer_churn_db`. Then copy `backend\.env.example` to `backend\.env` and set your password there. Never commit `.env`.

The `customers` table is created automatically when the server starts.

## Run

```powershell
cd backend
uvicorn app.main:app --reload
```

The API runs at http://127.0.0.1:8000.

## Endpoints

| Method | Path | Description |
| --- | --- | --- |
| GET | `/` | Welcome message |
| GET | `/health` | Application health status |
| POST | `/customers` | Create a customer |
| GET | `/customers` | List all customers |
| GET | `/customers/{customer_id}` | Get one customer |
| PUT | `/customers/{customer_id}` | Replace a customer's details |
| DELETE | `/customers/{customer_id}` | Delete a customer |

Interactive documentation is available at http://127.0.0.1:8000/docs.
