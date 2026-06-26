<div align="center">

# 🚀 DocMind AI

### Multimodal Receipt & Document Intelligence Platform

**OCR + LLM + Hybrid Validation — turning unstructured receipts into clean, structured, audit-ready data.**

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Groq](https://img.shields.io/badge/LLM-Llama%203.3%2070B%20%7C%20Groq-F55036)
![AWS](https://img.shields.io/badge/Deployed%20on-AWS%20EC2%20%7C%20S3-FF9900?logo=amazonaws&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

[🌐 Live Demo](http://13.204.94.64:8000/#) · [📂 GitHub Repo](https://github.com/hexcla) · [📧 Contact](vtu20557.soc.cse@gmail.com)

</div>

---

## 📌 Overview

**DocMind AI** is a production-style AI document intelligence platform that extracts structured data — line items, tax, subtotal, and grand total — from receipt and invoice images. It combines **OCR (EasyOCR)** with a **Groq-hosted LLM (Llama 3.3 70B)** in a **hybrid validation pipeline**, cross-checking both outputs and assigning a confidence score to every extraction.

Built and deployed end-to-end — from OCR/LLM pipeline design to cloud hosting on AWS — this project demonstrates the full lifecycle of a real-world GenAI application, not just a notebook experiment.

**Built for:**
- 🏢 Companies hiring for GenAI / AI Engineer roles wanting to see production-grade AI system design
- 🤝 Freelance clients needing automated receipt/invoice digitization for accounting, expense tracking, or ERP workflows

---

## 📑 Table of Contents

- [Key Features](#-key-features)
- [System Architecture](#️-system-architecture)
- [Screenshots](#-application-screenshots)
- [Tech Stack](#️-technology-stack)
- [Getting Started](#-getting-started)
- [Environment Variables](#-environment-variables)
- [API Reference](#-api-reference)
- [Project Structure](#-project-structure)
- [Live Deployment](#️-live-deployment)
- [Roadmap](#-roadmap)
- [Use Cases](#-freelance--business-use-cases)
- [Why This Project Stands Out](#-why-this-project-stands-out)
- [Author](#-author--freelance-availability)

---

## 🌟 Key Features

### 📷 OCR Extraction Engine
- EasyOCR-based text extraction from receipt/invoice images
- Multi-line and multi-block receipt support
- Bounding-box text detection
- Per-token OCR confidence scoring

### 🧠 LLM-Powered Understanding
- Groq API with **Llama 3.3 70B Versatile**
- Context-aware receipt parsing (handles messy, low-quality scans)
- Structured JSON output — line items, tax, subtotal, grand total
- Schema-consistent generation for downstream automation

### 🔀 Hybrid Validation Engine
- **Baseline Parser** (rule-based) + **LLM Parser** run in parallel
- Cross-validation between both outputs
- Dynamic confidence scoring based on agreement between parsers
- Flags low-confidence extractions for manual review (human-in-the-loop ready)

### 📊 Analytics Dashboard
- Real-time processing metrics
- Confidence score tracking across uploads
- Historical extraction analysis

### 📄 Export & Integration
- JSON and CSV export
- Clean REST API responses ready for ERP/accounting integration

### ☁️ Cloud-Native
- FastAPI backend
- Deployed on AWS (EC2 + S3)
- Docker & CI/CD ready (see [Roadmap](#-roadmap))

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User Uploads Receipt Image] --> B[FastAPI Backend]
    B --> C[EasyOCR Engine]
    B --> D[Groq LLM · Llama 3.3 70B]
    C --> E[Baseline Parser]
    D --> F[LLM Parser]
    E --> G[Hybrid Validation Engine]
    F --> G
    G --> H[Confidence Scoring Engine]
    H --> I[Structured JSON / CSV Output]
    I --> J[(S3 Storage)]
```

---

## 📸 Application Screenshots

| | |
|---|---|
| **Home Page** ![Home Page](docs/screenshots/01-home-page.png) | **Upload Receipt** ![Upload Receipt](docs/screenshots/02-upload-receipt.png) |
| **Camera Preview** ![Camera Preview](docs/screenshots/03-camera-preview.png) | **OCR Processing** ![OCR Processing](docs/screenshots/04-ocr-processing.png) |
| **Baseline Extraction** ![Baseline Result](docs/screenshots/05-baseline-result.png) | **LLM Extraction** ![LLM Result](docs/screenshots/06-llm-result.png) |
| **Hybrid Validation** ![Hybrid Analysis](docs/screenshots/07-hybrid-analysis.png) | **Confidence Score** ![Confidence Score](docs/screenshots/08-confidence-score.png) |
| **JSON Output** ![JSON Output](docs/screenshots/09-json-output.png) | |

---

## ⚙️ Technology Stack

| Layer | Technologies |
|---|---|
| **Backend** | FastAPI, Python 3.11 |
| **AI / ML** | EasyOCR, Groq API, Llama 3.3 70B Versatile |
| **Data Processing** | NumPy, Pandas, OpenCV, Pillow |
| **Frontend** | HTML5, CSS3, JavaScript |
| **Cloud Infrastructure** | AWS EC2, AWS S3, Nginx, Elastic IP |
| **Planned DevOps** | Docker, GitHub Actions, AWS ECS/ECR, CloudWatch |

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/hexcla/docmind-ai.git
cd docmind-ai
```

### 2. Create a Virtual Environment
```bash
python -m venv venv
```

**Windows**
```bash
venv\Scripts\activate
```

**Linux / macOS**
```bash
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
uvicorn app.main:app --reload
```

App will be available at:
```
http://127.0.0.1:8000
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=llama-3.3-70b-versatile
AWS_ACCESS_KEY_ID=your_aws_access_key
AWS_SECRET_ACCESS_KEY=your_aws_secret_key
S3_BUCKET_NAME=your_s3_bucket
```

> ⚠️ Never commit your `.env` file. Add it to `.gitignore`.

---

## 📡 API Reference

### Upload & Process a Receipt

```http
POST /upload
```

| Parameter | Type   | Description                          |
|-----------|--------|---------------------------------------|
| `file`    | Image  | Receipt or invoice image file         |
| `mode`    | string | `baseline` \| `llm` \| `hybrid`       |

**Example request:**
```bash
curl -X POST "http://127.0.0.1:8000/upload" \
  -F "file=@receipt.jpg" \
  -F "mode=hybrid"
```

**Example response:**
```json
{
  "mode": "hybrid",
  "confidence": 92,
  "llm": {
    "items": [
      { "name": "Chicken Burger", "price": 85000 }
    ],
    "subtotal": 303000,
    "tax": 36663,
    "grand_total": 369963
  }
}
```

---

## 📂 Project Structure

```text
Multimodal-Agent/
├── app/
│   ├── api/
│   ├── config/
│   ├── models/
│   ├── parsers/
│   ├── services/
│   ├── utils/
│   └── main.py
├── static/
├── templates/
├── tests/
├── docs/
├── deployment/
├── uploads/
├── requirements.txt
├── .env
└── README.md
```

---

## ☁️ Live Deployment

This project is deployed on **AWS** using a production-style single-instance architecture:

- **Compute:** AWS EC2 instance running the FastAPI application
- **Reverse Proxy:** Nginx, fronting the app over a custom domain
- **Networking:** Elastic IP for a stable, persistent public address
- **Storage:** AWS S3 for receipt image storage
- **DNS:** Custom domain mapped via a third-party DNS provider

> 🔗 Replace this with your live URL once published: `https://your-domain.com`

---

## 🗺️ Roadmap

**Shipped ✅**
- [x] FastAPI backend
- [x] OCR processing pipeline
- [x] LLM-based parsing
- [x] Hybrid validation engine
- [x] Confidence scoring
- [x] JSON / CSV export
- [x] AWS EC2 + S3 deployment with Nginx & custom domain

**Planned 🔜**
- [ ] Dockerization
- [ ] GitHub Actions CI/CD
- [ ] Migration to AWS ECS Fargate + ECR
- [ ] CloudWatch monitoring & alerting
- [ ] AWS Bedrock integration
- [ ] Invoice intelligence (multi-page, multi-vendor support)

---

## 💼 Freelance & Business Use Cases

| Use Case | Description |
|---|---|
| **Receipt Automation** | Digitize paper receipts into structured, queryable records |
| **Expense Management** | Auto-extract expenses for accounting/finance workflows |
| **Restaurant & Retail Analytics** | Mine itemized purchase data from receipts at scale |
| **Intelligent Document Processing** | General-purpose OCR + LLM pipeline for scanned documents |
| **ERP / CRM Integration** | Feed structured extraction output directly into business systems |

---

## 🏆 Why This Project Stands Out

- **Hybrid AI architecture** — combines deterministic OCR parsing with LLM reasoning rather than relying on either alone, improving reliability on noisy real-world receipts
- **Confidence-aware design** — every extraction is scored, enabling automated routing to human review instead of silently failing
- **Real cloud deployment** — not just a local demo; runs on AWS EC2 with Nginx, Elastic IP, and S3, behind a custom domain
- **API-first** — built to be integrated into accounting/ERP tools, not just used through a UI

---

## 👨‍💻 Author & Freelance Availability

**Yogendra Lakshman Kumar**
*GenAI Developer | LangChain · RAG · AWS · LLM Engineering*

Open to **full-time GenAI/AI Developer roles** and **freelance projects** involving document intelligence, RAG pipelines, and LLM-powered automation.

- 🔗 GitHub: [github.com/hexcla](https://github.com/hexcla)
- 💼 LinkedIn: *[add your LinkedIn URL]*
- 📧 Email: *[add your email]*
- 📍 Location: Pune, Maharashtra, India

**Core Skills:** Generative AI · FastAPI · Python · AWS Cloud · LangChain · Retrieval-Augmented Generation (RAG) · LLM Engineering · OCR & Document Intelligence

---

## ⭐ Support This Project

If you found this useful, consider starring the repo on GitHub — it helps with visibility for both hiring managers and potential clients.

## 📜 License

This project is licensed under the **MIT License**.
