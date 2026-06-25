# Meeting Intelligence System

An AI-powered Meeting Intelligence System built using **AWS Bedrock**, **LangChain**, and **Pydantic**.

The application analyzes meeting transcripts and automatically generates:

* Meeting Summary
* Key Discussion Points
* Action Items
* Decisions Taken
* Risks / Blockers

The project is designed as the foundation for a larger enterprise meeting intelligence platform that will eventually support database storage, semantic search, and a RAG-based chatbot over meeting history.

---

## Features

### Current Features

* Transcript ingestion from text files
* AWS Bedrock LLM integration
* LangChain-based prompt orchestration
* Structured response generation using Pydantic
* Automatic extraction of:

  * Summary
  * Key Points
  * Action Items
  * Decisions
  * Risks
* Rich formatted console output

### Planned Features

* SQLite persistence layer
* Titan Embeddings generation
* FAISS vector search
* Meeting history retrieval
* RAG chatbot for meeting Q&A
* Dashboard and analytics(Future Implementation)

---

# Tech Stack

### AI / LLM

* AWS Bedrock
* Mistral Small Model
* LangChain

### Backend

* Python

### Data Validation

* Pydantic

---

# Project Structure

```text
meeting-intelligence/

│
├── venv/
│
├── .env
│
├── app.py
│   Main application entry point
│
├── meeting_analyzer.py
│   Contains LangChain pipeline and transcript analysis logic
│
├── prompts.py
│   Stores prompt templates used for meeting analysis
│
├── schemas.py
│   Contains Pydantic models for structured output
│
├── transcript.txt
│   Sample meeting transcript input
│
├── test.py
│   Experimental testing file
│
├── requirements.txt
│   Project dependencies
│
└── README.md
```

---

# System Workflow

```text
Transcript
    │
    ▼
Prompt Template
    │
    ▼
AWS Bedrock (Mistral)
    │
    ▼
LangChain
    │
    ▼
Pydantic Validation
    │
    ▼
Structured Meeting Analysis
```

---


# Setup Instructions

## 1. Clone the Repository

```bash
git clone https://github.com/Adrijchakraborty/AWS_PROJECT

cd AWS_PROJECT
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -U -r requirements.txt
```

---

## 4. Configure AWS Credentials

Create a `.env` file in the project root.

```env
AWS_ACCESS_KEY_ID=YOUR_ACCESS_KEY
AWS_SECRET_ACCESS_KEY=YOUR_SECRET_KEY
AWS_SESSION_TOKEN=YOUR_SESSION_TOKEN
AWS_REGION=us-east-1
```

> Note: If using temporary credentials, ensure they are refreshed before expiration.

---

## 5. Add Meeting Transcript

Place the meeting transcript inside:

```text
transcript.txt
```

Example:

```text
John: Frontend development is complete.

Sarah: API integration is pending.

Mike: We should finish the integration before July.
```

---

## 6. Run the Application

```bash
python meeting_analyzer.py
```

---

# Example Output

```text
Meeting Summary
--------------------------------

Frontend development is complete.
API integration remains pending.
The team agreed to finish the API work before July.

Key Points
--------------------------------

• Frontend development completed
• API integration pending
• Deadline before July

Action Items
--------------------------------

• Sarah → Complete API integration

Decisions
--------------------------------

• Launch preparation can continue

Risks
--------------------------------

• Delay in API integration may affect launch timeline
```

---

# Current Development Status

| Module                     | Status     |
| -------------------------- | ---------- |
| AWS Bedrock Setup          | ✅ Complete |
| LangChain Integration      | ✅ Complete |
| Transcript Analysis        | ✅ Complete |
| Prompt Engineering         | ✅ Complete |
| Pydantic Structured Output | ✅ Complete |
| Rich Console Output        | ✅ Complete |
| SQLite Storage             | ⏳ Planned  |
| Titan Embeddings           | ⏳ Planned  |
| FAISS Integration          | ⏳ Planned  |
| RAG Chatbot                | ⏳ Planned  |

---

# Future Architecture

```text
Transcript
    │
    ▼
Bedrock LLM
    │
    ▼
Structured Analysis
    │
    ▼
SQLite Database
    │
    ▼
Titan Embeddings
    │
    ▼
FAISS Vector Store
    │
    ▼
RAG Chatbot
```

---

