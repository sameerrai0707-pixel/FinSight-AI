# FinSight AI 🚀
### Intelligent Financial Analytics & Risk Intelligence Platform

FinSight AI is an AI-powered financial analytics platform that combines Machine Learning, Data Science, Generative AI, and Agentic AI to deliver intelligent financial insights, credit risk assessment, fraud detection, and automated financial analysis.

The platform integrates a modern React frontend, FastAPI backend, machine learning pipelines, and locally hosted LLM capabilities through Ollama.

---

## 🌟 Key Features

### 1. Financial Analytics Dashboard
- Interactive financial dashboard.
- Transaction monitoring and analysis.
- Financial trends and insights.
- Visual analytics and reporting.

### 2. Credit Risk Prediction
- Machine Learning-based credit risk assessment.
- Applicant financial profile analysis.
- Risk prediction using trained ML pipelines.

### 3. Fraud Detection
- Transaction fraud detection.
- Fraud risk analysis.
- SHAP-based model explainability.
- Threshold optimization and confusion matrix analysis.

### 4. AI Financial Analyst
- Natural-language financial queries.
- AI-powered financial insights.
- Context-aware conversational analysis.
- LangChain and LangGraph integration.

### 5. AI Research & Reporting
- AI-assisted research capabilities.
- Automated financial reporting.
- Data-driven analytical insights.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python, JavaScript |
| Data Science | NumPy, Pandas |
| Machine Learning | Scikit-learn, XGBoost |
| Deep Learning | PyTorch |
| Explainable AI | SHAP |
| Backend | FastAPI |
| Frontend | React, Vite |
| AI & LLM | LangChain, LangGraph, Ollama |
| Database | PostgreSQL |
| Experiment Tracking | MLflow |
| Deployment | Docker, Docker Compose |
| Visualization | Recharts |

---

## 🏗️ Architecture

FinSight AI follows a modular architecture:

```text
                 REACT FRONTEND
                       |
                       |
                 FASTAPI BACKEND
                       |
          +------------+------------+
          |            |            |
     ML MODELS     AI ANALYST    DATABASE
          |            |
   +------+-----+   OLLAMA
   |            |      |
CREDIT RISK  FRAUD   LOCAL LLM
PREDICTION   DETECTION
```

---

## 📊 Machine Learning & Explainability

The project includes dedicated machine learning components for:

- Credit risk prediction.
- Fraud detection.
- Model evaluation.
- Threshold optimization.
- SHAP-based explainability.
- Confusion matrix analysis.

---

## 🐳 Docker Deployment

FinSight AI uses Docker Compose to run its main services:

- Frontend
- Backend
- Ollama LLM service

### Run the application

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate into the project:

```bash
cd FinSight-AI
```

Start the services:

```bash
docker compose up -d --build
```

### Application URLs

| Service | URL |
|---|---|
| Frontend | http://localhost:3000 |
| Backend API | http://localhost:8000 |
| API Documentation | http://localhost:8000/docs |
| Ollama | http://localhost:11434 |

---

## 📁 Project Structure

```text
FinSight-AI/
│
├── backend/
│   ├── api/
│   └── ai/
│
├── frontend/
│   └── src/
│
├── data/
├── models/
├── notebooks/
├── reports/
│   └── fraud_detection/
│
├── docker-compose.yml
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🔒 Disclaimer

FinSight AI is an educational and analytical demonstration project.

Its predictions and insights should not be considered professional financial advice or used as the sole basis for real-world financial decisions.

---

## 👨‍💻 Project Status

**Under Active Development**

Future improvements include:
- Cloud deployment.
- Advanced AI-powered financial insights.
- Improved model monitoring.
- Scalable backend architecture.
- Advanced analytics and reporting.

---

⭐ If you find this project interesting, consider giving the repository a star!