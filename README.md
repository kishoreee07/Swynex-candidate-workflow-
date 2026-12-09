# Task 02 – Build Application API

## Project
A small Flask REST API for a fictional recruitment portal. It uses the supplied synthetic practice records and supports creating, listing, and checking application status.

## Endpoints
| Method | Route | Purpose | Success |
|---|---|---|---|
| GET | `/` | API overview | 200 |
| POST | `/applications` | Create an application | 201 |
| GET | `/applications` | List all applications | 200 |
| GET | `/applications/<application_id>/status` | Get one application's status | 200 |

## Data fields
- `application_id`: synthetic identifier, preserved as text
- `role`: fictional application role
- `status`: fictional status (`pending`, `open`, or `closed`)
- `submitted_date`: supplied practice value; retained as text because the sample values are labels rather than actual ISO timestamps
- `reviewer_role`: fictional reviewer role

## Setup
1. Install Python 3.10 or later.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (recommended):
   - Windows: `python -m venv .venv` then `.venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Run: `python app.py`
6. Open `http://127.0.0.1:5000/` in a browser.

## Test with curl
List records:
`curl http://127.0.0.1:5000/applications`

Check status:
`curl http://127.0.0.1:5000/applications/APPLICATION-0001/status`

Create record (Windows PowerShell or a terminal with curl):
`curl -X POST http://127.0.0.1:5000/applications -H "Content-Type: application/json" -d "{\"application_id\":\"APPLICATION-TEST-100\",\"role\":\"owner\",\"status\":\"pending\",\"submitted_date\":\"Synthetic date label\",\"reviewer_role\":\"viewer\"}"`

## Validation
See `validation-template.csv` and `validation-results.csv`. Automated checks are included in `test_api.py`. Test evidence is summarized in `validation-evidence.txt`.

## Input-to-output workflow
- Original input: `practice-data.csv` (24 synthetic records, 5 fields).
- Data dictionary: `data-dictionary.csv`.
- Working JSON store: `applications.json`, initialized from the supplied `mock-input.json`.
- API: `app.py` reads/writes the JSON store.
- Test/validation artifacts: `test_api.py`, `validation-results.csv`, `validation-evidence.txt`.

## Assumptions and limitations
- This is a local learning/demo API, not production software.
- The data is synthetic and contains no real applicant details.
- `submitted_date` values in the supplied dataset are labels such as `Submitted Date 1`, not valid ISO date/time values; they are preserved without conversion.
- Allowed status values are `pending`, `open`, and `closed`, based on the supplied records.
- The JSON file is the persistence layer; there is no database, authentication, authorization, or deployment configuration.
- The API is intended to run locally and must not be connected to real accounts or production systems.
