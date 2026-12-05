# 🚀 Prompt Automation System

### AI-Powered Criticality and Automation Risk Assessment Using Google Gemini

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688)
![Google Gemini](https://img.shields.io/badge/Google-Gemini-orange)
![LangChain](https://img.shields.io/badge/LangChain-Framework-green)
![Pydantic](https://img.shields.io/badge/Pydantic-Validation-red)
![Pytest](https://img.shields.io/badge/Pytest-Testing-blue)
![Tests](https://img.shields.io/badge/Tests-74%20Passed-brightgreen)
![Status](https://img.shields.io/badge/Status-Completed-success)

**Python** | **FastAPI** | **Google Gemini** | **LangChain** | **Pydantic** | **Pytest**

---

## 📌 1. Project Overview

The **Prompt Automation System** is an AI-powered application that evaluates whether tasks can be safely automated using Artificial Intelligence (AI) and Quantum Computing.

The system uses **Google Gemini through LangChain** to analyze tasks, identify potential risks, evaluate automation feasibility, and generate structured recommendations.

It focuses on three criticality levels:

- **Low Criticality:** Tasks with limited consequences if automation fails.
- **Medium Criticality:** Tasks that require accuracy, reliability, and risk management.
- **High Criticality:** Sensitive tasks where errors can have serious consequences, such as medical decision-making.

The application provides risk analysis, mitigation strategies, advantages, disadvantages, and human-review recommendations through REST APIs.

## 🎯 2. Problem Statement

Automation is increasingly used in different industries. However, not every task is suitable for complete automation.

Automating a task without evaluating its criticality can introduce risks such as incorrect decisions, security vulnerabilities, financial loss, and safety concerns.

This project addresses the problem by developing an AI-powered system that evaluates automation feasibility and associated risks before recommending automation.

## 💡 3. Project Objectives

- Analyze the automation feasibility of medium-criticality e-commerce tasks.
- Evaluate the benefits and limitations of automating high-criticality medical tasks.
- Identify potential risks and provide suitable mitigation strategies.
- Compare Artificial Intelligence and Quantum Computing for low-, medium-, and high-criticality tasks.
- Generate structured analysis using Google Gemini.
- Provide fallback responses when the AI service is unavailable.
- Recommend human supervision for sensitive and high-risk decisions.

## 🧩 4. Key Features

### 4.1 E-Commerce Automation Analysis

Evaluates whether medium-criticality e-commerce activities can be automated.

The analysis includes:

- Automation feasibility.
- Five advantages and five disadvantages.
- Potential risks and their severity.
- Risk mitigation strategies.
- Overall recommendation.
- Risk score and human-review requirement.

### 4.2 Medical Automation Analysis

Evaluates the feasibility and safety of automating high-criticality medical tasks.

The analysis includes:

- Five advantages of medical automation.
- Five disadvantages and limitations.
- Potential safety risks.
- Risk severity and mitigation strategies.
- Overall recommendation.
- Human-review indication.

**Important:** The system provides decision-support analysis. It does not replace qualified medical professionals or make clinical decisions.

### 4.3 AI vs Quantum Computing Comparison

Compares Artificial Intelligence and Quantum Computing for different criticality levels.

The comparison covers:

- Low-criticality tasks.
- Medium-criticality tasks.
- High-criticality tasks.
- Five advantages of each technology.
- Five disadvantages of each technology.
- Feasibility and suitability.
- Risks and mitigation strategies.
- Final comparative recommendation.

### 4.4 Risk Assessment Engine

The risk engine evaluates identified risks using predefined risk information and severity scores.

It provides:

- Risk identification.
- Severity classification.
- Risk scoring.
- Mitigation recommendations.
- Criticality-based assessment.

### 4.5 Gemini AI Integration

- Integrates Google Gemini using LangChain.
- Uses structured output with Pydantic schemas.
- Validates generated AI responses.
- Supports configured model selection.
- Handles AI service errors.

### 4.6 Fallback Mechanism

If the Gemini service is temporarily unavailable, the application can use predefined fallback responses for supported analysis tasks.

This improves application reliability and allows the API to return useful responses even when the external AI service encounters an issue.

If both the AI service and fallback service fail, the application returns an appropriate HTTP 503 error response.

## 🏗️ 5. System Architecture

The application follows a modular backend architecture.

```text
                  USER / API CLIENT
                         |
                         v
                   FASTAPI SERVER
                         |
                         v
                   API ENDPOINTS
                         |
             +-----------+-----------+
             |           |           |
             v           v           v
         E-COMMERCE   MEDICAL     QUANTUM
         ANALYSIS     ANALYSIS    COMPARISON
             |           |           |
             +-----------+-----------+
                         |
                         v
                     AI SERVICE
                         |
                         v
                      LANGCHAIN
                         |
                         v
                    GOOGLE GEMINI
                         |
              +----------+----------+
              |                     |
              v                     v
        STRUCTURED OUTPUT      ERROR HANDLING
              |                     |
              v                     v
        PYDANTIC SCHEMAS      FALLBACK SERVICE
              |                     |
              +----------+----------+
                         |
                         v
                    RISK ENGINE
                         |
                         v
              STRUCTURED API RESPONSE
```

## 🛠️ 6. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| FastAPI | Backend framework and REST API development |
| Google Gemini | AI-powered task analysis |
| LangChain | Integration with the Gemini language model |
| Pydantic | Data validation and structured responses |
| Uvicorn | ASGI server |
| python-dotenv | Environment variable management |
| Pytest | Automated testing |
| HTTPX | API testing |
| unittest.mock | Mocking external AI services during testing |
| Swagger UI | Interactive API documentation |

## 📂 7. Project Folder Structure

The complete backend project is organized as follows:

```text
prompt-automation-system/
│
└── backend/
    │
    ├── app/
    │   ├── __init__.py
    │   ├── main.py
    │   ├── ai_service.py
    │   ├── fallback_service.py
    │   ├── risk_engine.py
    │   │
    │   └── schemas/
    │       ├── __init__.py
    │       ├── analysis.py
    │       ├── common.py
    │       └── comparison.py
    │
    ├── tests/
    │   ├── __init__.py
    │   ├── test_ai_service.py
    │   ├── test_api.py
    │   ├── test_comparison_schema.py
    │   ├── test_fallback_service.py
    │   ├── test_integration.py
    │   ├── test_medical_safety.py
    │   ├── test_quantum_service.py
    │   ├── test_risk_engine.py
    │   └── test_security.py
    │
    ├── .env.example
    ├── .gitignore
    ├── project_structure.txt
    ├── pytest.ini
    ├── README.md
    ├── requirements.txt
    └── requirements-dev.txt
```

**Note:** The local `.env` file and `venv/` directory are intentionally excluded from the GitHub repository.

### File Descriptions

**Application Files — app/**

| File | Description |
|---|---|
| `__init__.py` | Initializes the application package. |
| `main.py` | Creates the FastAPI application and defines API endpoints, request handling, and responses. |
| `ai_service.py` | Integrates Google Gemini through LangChain and handles AI-generated structured analysis. |
| `fallback_service.py` | Provides predefined responses when the AI service is unavailable. |
| `risk_engine.py` | Identifies risks, evaluates severity, calculates risk scores, and provides mitigation information. |

**Schema Files — app/schemas/**

| File | Description |
|---|---|
| `__init__.py` | Initializes the schemas package. |
| `analysis.py` | Defines Pydantic models for task analysis requests. |
| `common.py` | Contains common schema definitions used across the application. |
| `comparison.py` | Defines structured schemas for AI and Quantum Computing comparisons. |

**Testing Files — tests/**

| File | Description |
|---|---|
| `__init__.py` | Initializes the testing package. |
| `test_ai_service.py` | Tests AI service functionality. |
| `test_api.py` | Tests API endpoints and responses. |
| `test_comparison_schema.py` | Tests comparison schema validation. |
| `test_fallback_service.py` | Tests fallback response functionality. |
| `test_integration.py` | Tests integration between application components. |
| `test_medical_safety.py` | Tests medical safety-related requirements. |
| `test_quantum_service.py` | Tests Quantum Computing comparison functionality. |
| `test_risk_engine.py` | Tests risk identification and scoring logic. |
| `test_security.py` | Tests implemented security and input-validation behavior. |

**Configuration and Documentation Files**

| File | Description |
|---|---|
| `.env` | Stores the local Gemini API key and model configuration. Never upload this file. |
| `.env.example` | Provides a safe template for environment variables. |
| `.gitignore` | Prevents sensitive and unnecessary files from being committed. |
| `project_structure.txt` | Contains a text reference of the project structure. |
| `pytest.ini` | Configures the Pytest test environment. |
| `README.md` | Provides project documentation and setup instructions. |
| `requirements.txt` | Lists the packages required to run the application. |
| `requirements-dev.txt` | Lists additional development and testing dependencies. |
| `venv/` | Local Python virtual environment, excluded from GitHub. |

## 🔄 8. Application Workflow

1. The user sends an analysis request through a REST API.
2. FastAPI receives and validates the request.
3. The appropriate analysis service is selected.
4. LangChain sends the analysis request to Google Gemini.
5. Gemini generates an AI-based response.
6. Pydantic validates the structured output.
7. The risk engine evaluates risks and mitigation strategies where applicable.
8. If the AI service fails, the fallback service provides a predefined response.
9. FastAPI returns the final structured JSON response.

## 🌐 9. API Endpoints

The application provides the following endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Displays the application home information. |
| GET | `/health` | Checks application health. |
| GET | `/api/criticality` | Returns available criticality levels. |
| GET | `/api/risks/{task_type}` | Returns risk information for a supported task type. |
| POST | `/api/analyze/ecommerce` | Analyzes e-commerce automation feasibility. |
| POST | `/api/analyze/medical` | Analyzes medical automation feasibility and safety. |
| POST | `/api/analyze/quantum` | Compares AI and Quantum Computing. |

### Interactive API Documentation

FastAPI automatically generates Swagger documentation.

After starting the server, open:

**Swagger UI:**

http://127.0.0.1:8000/docs

Use Swagger UI to:

- View available API endpoints.
- Enter JSON request bodies.
- Execute API requests.
- Inspect response data and HTTP status codes.

**ReDoc:**

http://127.0.0.1:8000/redoc

## ⚙️ 10. Installation and Setup

### Prerequisites

Install the following:

- Python 3.10 or above.
- pip package manager.
- Visual Studio Code or another Python editor.
- Google Gemini API key.

### Step 1: Clone the Repository

```bash
git clone https://github.com/amrutha-sunkara/prompt-automation-system.git
```

### Step 2: Navigate to the Backend

```bash
cd prompt-automation-system/backend
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements-dev.txt
```

### Step 6: Configure Environment Variables

Create a `.env` file inside the `backend` directory.

Add your own Gemini API key and the model configuration used by your application:

```env
GOOGLE_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-2.5-flash
```

Replace the placeholder with your actual API key.

**Security Note:** Never upload your actual `.env` file or expose your API key in source code, screenshots, or public repositories.

### Step 7: Start the Application

```bash
uvicorn app.main:app --reload
```

The server will run at:

http://127.0.0.1:8000

Open Swagger UI:

http://127.0.0.1:8000/docs

## 🧪 11. Testing

The project uses Pytest for automated testing.

### Run the Complete Test Suite

```bash
pytest -v
```

### Run a Particular Test File

```bash
pytest tests/test_api.py -v
```

### Run Tests with a Short Summary

```bash
pytest -q
```

### Testing Coverage

The test suite includes:

- AI service tests.
- API endpoint tests.
- Pydantic schema validation.
- Fallback service tests.
- Integration tests.
- Medical safety tests.
- Quantum comparison tests.
- Risk engine tests.
- Security and input-validation tests.
- Error handling and fallback scenarios.

### Final Test Results

**Latest verified full test-suite result:**

```text
74 passed in 0.94s
```

| Test Result | Count |
|---|---:|
| Total Tests | 74 |
| Passed | 74 |
| Failed | 0 |
| Pass Percentage | 100% |

All 74 automated tests passed in the latest reported full-suite execution.

The expanded test suite covers API functionality, validation, risk assessment, fallback behavior, integration scenarios, and error handling.

In addition to automated tests, the main API endpoints were manually tested through Swagger UI with successful Gemini-generated responses.

## 🔐 12. Security and Reliability

The project includes several baseline security and reliability measures:

- Environment variables are used to store API credentials.
- `.env` is excluded from Git tracking.
- Pydantic validates incoming request data and structured responses.
- Exception handling manages AI service errors.
- Fallback responses support service availability.
- Automated tests cover security-related behavior.
- Medical analysis includes a human-review requirement.
- HTTP error responses are used for unsupported requests and service failures.

**Note:** These measures provide a baseline for the project. A production deployment would require additional security reviews, monitoring, rate limiting, and appropriate access controls.

## 📊 13. Expected Output

The API returns structured JSON responses containing relevant analysis information.

Depending on the endpoint, the response can include:

- Task criticality.
- Automation feasibility.
- AI-generated summary.
- Advantages and disadvantages.
- Identified risks.
- Risk severity.
- Risk scores.
- Mitigation strategies.
- Human-review requirements.
- Final recommendations.

## 🌟 14. Project Highlights

- Real integration with Google Gemini.
- LangChain-based LLM interaction.
- Modular FastAPI backend architecture.
- Structured AI responses using Pydantic.
- Criticality-based automation assessment.
- Risk scoring and mitigation recommendations.
- AI versus Quantum Computing comparison.
- Fallback handling for AI service failures.
- Medical human-review enforcement.
- Input validation and error handling.
- Expanded automated test suite with **74 passing tests**.

## 🚀 15. Future Enhancements

Possible future improvements include:

- Interactive frontend dashboard.
- User authentication and role-based access.
- Analysis history and report generation.
- Downloadable PDF assessment reports.
- Additional industry-specific risk databases.
- Advanced monitoring and deployment configuration.
- Continuous Integration using GitHub Actions.

These are possible extensions and are not required for the current backend implementation.

## 👩‍💻 16. Author and Repository

**Project Name:** Prompt Automation System

**Project Type:** AI-Powered Criticality and Automation Risk Assessment

**Repository:** [GitHub - Prompt Automation System](https://github.com/amrutha-sunkara/prompt-automation-system)

**Developed Using:** Python, FastAPI, LangChain, Google Gemini, and Pytest.

## 📄 17. License

This project is intended for educational and hackathon purposes.

Add a formal license file if you choose to distribute it under a specific open-source license.

---

## 🏁 Conclusion

The Prompt Automation System demonstrates how Large Language Models can support automation feasibility analysis, criticality assessment, risk identification, and technology comparison.

By combining Google Gemini, LangChain, FastAPI, Pydantic, and a dedicated risk engine, the application provides a structured approach to evaluating the opportunities and limitations of AI-powered automation.

The system also demonstrates the importance of human supervision for sensitive tasks, reliable fallback mechanisms, structured data validation, and automated software testing.

**The project has successfully completed its expanded automated test suite with 74 passing tests and zero failures.**

**This project provides a practical demonstration of integrating AI into real-world automation risk assessment and decision-support applications.**

**Developed as a Hackathon Project.**