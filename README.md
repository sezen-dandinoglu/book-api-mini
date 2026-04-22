# Book API Mini 📚

A simple RESTful API built with FastAPI to manage books using a JSON file.

## 🚀 Features

- Get all books
- Get a book by ID
- Create a new book
- Update a book
- Delete a book
- JSON file-based storage

## 🛠 Tech Stack

- Python 3.13
- FastAPI
- Pydantic

## 📂 Project Structure
.
├── main.py
├── schemas.py
├── books.json
└── requirements.txt


## ⚙️ Setup

### 1. Clone the repo
```bash
git clone <your-repo-url>
cd book-api-mini

2. Create virtual environment
```bash
python -m venv .venv
source .venv/bin/activate  # Mac/Linux

3. Install dependencies
```bash
pip install -r requirements.txt

4. Run the API
```bash
uvicorn main:app --reload

5. Open in browser
http://127.0.0.1:8000/docs

📌 API Endpoints
Method	Endpoint	Description
GET	/books		Get all books
GET	/books/{id}	Get book by ID
POST	/books	   	Create a new book
PUT	/books/{id}	Update a book
DELETE	/books/{id}	Delete a book

🌎 Live Demo
API is deployed and accessible at:
https://book-api-mini.onrender.com/docs

Example endpoints:
- GET /items
- POST /items

🧠 What I Practiced
- FastAPI endpoint design
- Request & response schemas
- CRUD operations
- JSON-based data handling
- API error handling

🔥 Built as a reinforcement project after database-backed API development.
