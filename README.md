# 🧾 Invoice Generator API

A simple **Django REST Framework**-based API for generating invoices dynamically.  
It allows you to send company, client, and item details in JSON format, automatically calculates subtotal, tax, and total, and returns the structured invoice data in response.

---

## 🚀 Features

- Create new invoices with nested company, client, and item details
- Automatic subtotal, tax, and total calculation
- Clean JSON-based API response
- Extensible for PDF generation or front-end integration

---

## ⚙️ Setup & Installation

### 1. Create a Virtual Environment and Activate It

```bash
python -m venv venv
venv\Scripts\activate
```

### 2. Install Required Packages

```bash
pip install -r requirements.txt
```

### 3. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Run the Development Server

```bash
python manage.py runserver
```

## 📮 API Endpoint

The API will be available at:  
👉 `http://127.0.0.1:8000/api/generate-invoice/`

---

## 🧠 Example Request (JSON Body)

```json
{
  "company": {
    "company_name": "Tech Solutions",
    "name": "Ali",
    "address": "123 Main Street, Lahore",
    "zip_code": "54000",
    "country": "PK"
  },
  "client": {
    "company_name": "Solution Inc.",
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
      "unit_price": 100.0,
      "tax_rate": 14.0
    },
    {
      "description": "Website Maintenance",
      "quantity": 1,
      "unit_price": 200.0,
      "tax_rate": 10.0
    }
  ]
}
```

---

## 🧾 Example Response

```json
{
  "id": 1,
  "invoice_no": "1",
  "issue_date": "2025-11-05",
  "due_date": "2025-12-05",
  "company": {
    "id": 1,
    "company_name": "Tech Solutions",
    "name": "Ali",
    "address": "123 Main Street, Lahore",
    "zip_code": "54000",
    "country": "PK"
  },
  "client": {
    "id": 1,
    "company_name": "Solution Inc.",
    "name": "Ali Raza",
    "address": "456 Market Road, Karachi",
    "zip_code": "75000",
    "country": "PK"
  },
  "items": [
    {
      "id": 1,
      "description": "Brochure Design",
      "quantity": "2.00",
      "unit_price": "100.00",
      "tax_rate": "14.00",
      "amount": "228.00"
    },
    {
      "id": 2,
      "description": "Website Maintenance",
      "quantity": "1.00",
      "unit_price": "200.00",
      "tax_rate": "10.00",
      "amount": "220.00"
    }
  ],
  "subtotal": 400.0,
  "tax_total": 48.0,
  "total": 448.0
}
```

---

## 🧩 Tech Stack

- **Python 3.10+**
- **Django 5.x**
- **Django REST Framework**
- **SQLite (default)**

---

## 🧠 How It Works

1. User sends JSON body with company, client, and item details.
2. API validates and creates or reuses company/client records.
3. Each item’s subtotal, tax, and amount are calculated.
4. Invoice totals are computed and stored in the database.
5. A complete invoice JSON is returned in the response.

---

## 💡 Future Enhancements

- PDF invoice generation
- JWT authentication for API access
- Admin panel customization
- Email invoice sending

---

## 👨‍💻 Author

**Shahzada Rizwan Ali**  
📍 Lahore, Pakistan  
💼 Software Engineer || Python | Django | Django Rest FrameWork | FastApi
📧 shahzadarizwanali01@gmail.com

---

### ⭐ If you like this project, don’t forget to star the repo!
