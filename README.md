
# Prompt Automation System

An AI-powered system that evaluates automation feasibility, criticality, risks, and safety using Google Gemini and rule-based risk assessment.

## Project Overview

The Prompt Automation System analyzes whether tasks can be safely automated using Artificial Intelligence.

It evaluates tasks across different criticality levels and provides:
- Automation feasibility analysis
- Five advantages and five disadvantages
- Risk identification and mitigation strategies
- Risk scoring and criticality assessment
- Human supervision recommendations
- AI and quantum computing comparison
- Fallback responses when the AI service is unavailable

## Main Features

### 1. E-commerce Automation
Evaluates AI automation for:
- Product recommendations
- Payment verification
- Fraud detection
- Customer support
- Order processing

### 2. Medical Automation
Evaluates AI applications in:
- Medical diagnosis support
- Patient monitoring
- Medical data analysis
- Clinical decision support

Medical automation requires qualified human supervision.

### 3. AI vs Quantum Computing
Compares AI and quantum computing across:
- Low-criticality tasks
- Medium-criticality tasks
- High-criticality tasks
- Feasibility and limitations
- Risks and mitigation strategies

### 4. Risk Assessment
The risk engine calculates risk scores and classifies risk levels.

### 5. Fallback Mechanism
Provides predefined responses when Gemini is unavailable.

## Technology Stack

- Python
- FastAPI
- Google Gemini
- LangChain
- Pydantic
- Pytest
- Uvicorn

## Project Structure

```text
backend/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── ai_service.py
│   ├── fallback_service.py
│   ├── risk_engine.py
│   └── schemas/
│       ├── __init__.py
│       ├── common.py
│       ├── analysis.py
│       └── comparison.py
├── tests/
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
├── requirements-dev.txt
├── pytest.ini
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the backend folder

```bash
cd backend
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements-dev.txt
```

### 6. Configure environment variables

Create a `.env` file using `.env.example` as a reference.

Add your Gemini API key:

```env
GOOGLE_API_KEY=your_actual_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
GEMINI_FALLBACK_MODEL=
```

Never commit your actual `.env` file.

## Run the Application

```bash
uvicorn app.main:app --reload
```

The backend runs at:

http://127.0.0.1:8000

## API Documentation

FastAPI interactive documentation:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Home |
| GET | `/health` | Health check |
| POST | `/api/analyze/ecommerce` | E-commerce automation analysis |
| POST | `/api/analyze/medical` | Medical automation analysis |
| POST | `/api/analyze/quantum` | AI vs Quantum comparison |
| GET | `/api/risks/{task_type}` | Risk assessment |
| GET | `/api/criticality` | Criticality information |

## Run Tests

```bash
pytest
```

Run tests with detailed output:

```bash
pytest -v
```

## Safety and Security

- Input validation using Pydantic
- Environment variables for API credentials
- API failure handling
- Rule-based risk assessment
- Human supervision for medical automation
- Structured AI responses
- Predefined fallback responses

## Future Enhancements

- Frontend dashboard
- User authentication and role-based access
- Advanced risk visualization
- More automation domains
- Database integration
- Expanded automated testing

## Conclusion

The Prompt Automation System combines generative AI and rule-based risk assessment to evaluate automation opportunities responsibly. It emphasizes feasibility, safety, risk mitigation, and human oversight in critical applications.
