# AI Resume Analyzer

An AI-powered Resume Analyzer that evaluates resumes against target job roles using Google Gemini, Retrieval-Augmented Generation (RAG), ChromaDB, Flask, and MySQL.

## 🚀 Project Overview

AI Resume Analyzer helps candidates understand how well their resumes match a particular job role. Users can upload their PDF resumes and receive AI-generated feedback, including skill analysis, missing skills, strengths, weaknesses, and improvement suggestions.

## ✨ Features

- **PDF Resume Upload:** Upload resumes in PDF format.
- **Resume Parsing:** Extract text from PDF documents using PyPDF.
- **AI-Powered Analysis:** Analyze resumes using Google Gemini.
- **RAG Integration:** Retrieve relevant resume information using ChromaDB.
- **Job Match Score:** Evaluate resume suitability for a target job role.
- **Skill Gap Analysis:** Identify technical skills, soft skills, and missing skills.
- **Improvement Suggestions:** Get recommendations to improve your resume.
- **Project Recommendations:** Receive project suggestions based on skill gaps.
- **MySQL Integration:** Store candidate details and analysis results.
- **Dashboard:** View analysis statistics, candidate history, and charts.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| Google Gemini | AI-powered resume analysis |
| ChromaDB | Vector database |
| RAG | Context retrieval |
| MySQL | Database management |
| HTML | Frontend structure |
| CSS | Frontend styling |
| JavaScript | Interactive charts |
| PyPDF | PDF text extraction |

## 📂 Project Structure

```text
AI-Resume-Analyzer/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── backend/
│   ├── resume_parser.py
│   ├── llm_analyzer.py
│   ├── rag_pipeline.py
│   ├── vector_store.py
│   ├── database.py
│   └── save_analysis.py
│
├── templates/
│   ├── index.html
│   ├── result.html
│   └── dashboard.html
│
├── uploads/
├── vector_db/
└── .env
```

*Local folders and environment files are excluded from GitHub using `.gitignore`.*

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/SahilKumar-sk18/AI-Resume-Analyzer.git
```

### 2. Open the project

```bash
cd AI-Resume-Analyzer
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root.

Add your own credentials:

```env
GEMINI_API_KEY=your_gemini_api_key

DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=ai_resume_analyzer
```

Never upload your `.env` file or share your API keys.

### 6. Configure MySQL

Create the database:

```sql
CREATE DATABASE ai_resume_analyzer;
```

Create the required tables: `candidates`, `skills`, and `recommendations` using the SQL schema in the project setup.

### 7. Run the application

```bash
python app.py
```

Open your browser:

```text
http://127.0.0.1:5000/
```

Dashboard:

```text
http://127.0.0.1:5000/dashboard
```

## 🔄 Application Workflow

1. User uploads a PDF resume.
2. Flask receives the uploaded file.
3. PyPDF extracts resume text.
4. ChromaDB stores and retrieves relevant resume information.
5. Gemini analyzes the retrieved information against the selected job role.
6. MySQL stores the analysis results.
7. The application displays the analysis report and dashboard.

## 🎯 Learning Outcomes

Through this project, I explored:

- Flask application development.
- Working with Large Language Models (LLMs).
- Retrieval-Augmented Generation (RAG).
- Vector databases and semantic search.
- PDF text extraction.
- MySQL database integration.
- Backend and frontend integration.
- Building an end-to-end AI application.

## 🔮 Future Improvements

- Downloadable PDF analysis reports.
- User authentication and authorization.
- Individual candidate report history.
- Advanced resume scoring.
- Improved analysis performance.
- Cloud deployment.

## 👨‍💻 Developer

**Sahil Kumar**

B.Tech – Cyber Security

GitHub: [SahilKumar-sk18](https://github.com/SahilKumar-sk18)

LinkedIn: [Sahil Kumar](https://www.linkedin.com/in/sahil-kumar-b165b2448/)

---

⭐ If you find this project interesting, consider giving the repository a star!