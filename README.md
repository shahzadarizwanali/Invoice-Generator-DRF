# Invoice Generator

## Setup & Installation

1. Create virtualenv and activate

   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

2. Install requirements

   ```bash
   pip install -r requirements.txt
   ```

3. Make migrations & migrate

   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. Run server
   ```bash
   python manage.py runserver
   ```

## Endpoint

POST /api/generate-invoice/ -> creates invoice and returns JSON

## JSON Body

{
"company": {
"company_name": "Tech Solutions",
"name": "Ali",
"address": "123 Main Street, Lahore",
"zip_code": "54000",
"country": "PK"
},
"client": {
"company_name": "solution Inc.",
"name": "Ali Raza",
"address": "456 Market Road, Karachi",
"zip_code": "75000",
"country": "PK"
},
"invoice_no": 1,
"issue_date": "2025-11-05",
"due_date": "2025-12-05",
"items": [
{
"description": "Brochure Design",
"quantity": 2,
"unit_price": 100.00,
"tax_rate": 14.00
},
{
"description": "Website Maintenance",
"quantity": 1,
"unit_price": 200.00,
"tax_rate": 10.00
}
]
}
