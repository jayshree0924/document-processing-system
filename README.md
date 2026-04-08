# 📂 Async Document Processing System

## 🚀 Overview

This project is a full-stack asynchronous document processing system that allows users to upload documents, process them in the background, review extracted data, and export finalized results.

---

## 🧠 Architecture Overview

Frontend:

* React (TypeScript)
* Axios for API communication

Backend:

* FastAPI (Python)
* PostgreSQL (Database)
* Celery (Async processing)
* Redis (Message broker)

---

## ⚙️ Workflow

1. User uploads one or more documents
2. Metadata stored in PostgreSQL
3. Celery processes files asynchronously
4. Progress updated in near real-time
5. User reviews extracted structured output
6. User edits and finalizes data
7. Final results exported as JSON & CSV

---

## 🛠️ Setup Instructions

### 🔹 Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

---

### 🔹 Database Setup

Ensure PostgreSQL is running on port **5433**

Update:

```python
DATABASE_URL = "postgresql://postgres:YOUR_PASSWORD@localhost:5433/docdb"
```

---

### 🔹 Start Services

Redis:

```bash
redis-server --port 6380
```

Backend:

```bash
uvicorn app.main:app --reload
```

Celery:

```bash
celery -A app.celery_app.celery worker --pool=solo --loglevel=info
```

---

### 🔹 Frontend

```bash
cd frontend
npm install
npm start
```

---

## ▶️ Run Steps

1. Open http://localhost:3000
2. Upload one or more files
3. Track job progress
4. Open details page
5. Edit extracted data
6. Save and finalize
7. Check exported files in:

```bash
backend/exports/
```

---

## 📊 Features

* Multi-file upload
* Async processing with Celery
* Redis-based messaging
* Progress tracking
* Dashboard with search, filter, sort
* Editable structured output
* Finalization workflow
* Export JSON & CSV

---

## 📁 Sample Test Files

Include:

* sample1.pdf
* sample2.txt

---

## 📤 Sample Outputs

Located in:

```bash
backend/exports/
```

Includes:

* JSON files
* CSV files

---

## ⚠️ Assumptions

* Files are small/medium size
* Processing is simulated
* Local environment execution

---

## ⚖️ Trade-offs

* Used polling instead of WebSockets
* Simplified UI design
* No heavy document parsing (mock logic)

---

## 🚧 Limitations

* No authentication system
* No cloud deployment
* No real OCR/AI processing
* Local storage only

---

## 🤖 AI Usage Disclosure

AI tools (ChatGPT) were used for:

* Debugging issues
* Designing architecture
* Improving frontend and backend structure

All implementation and integration were done manually.

---

## 🎥 Demo Video

(https://drive.google.com/drive/folders/1jE5Zlt3zesaNMPMVnJLWhpaNZw3zcEhU?usp=drive_link)

---

## ✅ Conclusion

This system demonstrates:

* Asynchronous job execution
* Scalable backend design
* Full-stack integration
* Real-time progress tracking

---
