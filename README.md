# VulnPilot

**Context-aware Vulnerability Assessment & Prioritization Platform**

VulnPilot is a vulnerability management project designed to transform technical security findings into actionable, risk-based priorities.

Instead of relying exclusively on scanner severity ratings, the platform introduces contextual risk factors to help security teams understand which vulnerabilities deserve attention first.

> **Project status:** MVP — actively under development.

## Overview

Security scanners can identify hundreds or thousands of vulnerabilities across an environment. However, a high CVSS score alone does not necessarily represent the highest business risk.

VulnPilot explores a more contextual approach by combining vulnerability severity, exploitation likelihood, known exploitation activity, asset exposure, and business criticality.

The goal is to provide a transparent and explainable prioritization model that supports vulnerability remediation decisions.

## Key Features

### Implemented

- Finding creation and retrieval through a REST API.
- Context-aware vulnerability risk scoring.
- PostgreSQL persistence.
- Basic Streamlit dashboard.
- Docker Compose-based environment.
- Initial automated unit tests.

### Planned

- Automated vulnerability intelligence enrichment using public sources.
- NVD integration for CVE information and CVSS data.
- FIRST EPSS integration for exploitation probability.
- CISA Known Exploited Vulnerabilities (KEV) catalog integration.
- Scanner report ingestion (Nessus and Greenbone/OpenVAS).
- MITRE ATT&CK contextual mapping.
- Improved dashboards and remediation insights.

*Planned integrations are not yet represented as implemented capabilities.*

## Risk Scoring Model

VulnPilot currently uses an experimental weighted scoring model to calculate a contextual risk score from 0 to 100.

| Risk factor | Weight |
|---|---:|
| CVSS severity | 20% |
| EPSS exploitation probability | 20% |
| Known Exploited Vulnerability (KEV) | 25% |
| Internet exposure | 15% |
| Business criticality | 20% |

### Risk classification

| Score | Risk level |
|---|---|
| 80–100 | Critical |
| 60–79.99 | High |
| 35–59.99 | Medium |
| 0–34.99 | Low |

**Important:** This is a project-specific experimental model, not an official industry standard or a replacement for CVSS. Its weights and thresholds are intended to evolve as the project develops.

The model aims to improve prioritization through explainable risk factors rather than relying on a single severity metric.

## Architecture

VulnPilot follows a modular monolithic architecture.

```text
                    +----------------------+
                    |   Streamlit Dashboard|
                    +----------+-----------+
                               |
                               v
                    +----------------------+
                    |      FastAPI         |
                    |      REST API        |
                    +----------+-----------+
                               |
             +-----------------+-----------------+
             |                 |                 |
             v                 v                 v
      +-------------+  +---------------+  +-------------+
      | Risk Engine |  | Finding       |  | Enrichment  |
      |             |  | Management    |  | (Planned)   |
      +-------------+  +---------------+  +-------------+
                               |
                               v
                    +----------------------+
                    |     PostgreSQL       |
                    +----------------------+
```

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python 3.12 |
| API | FastAPI |
| Data validation | Pydantic |
| ORM | SQLAlchemy |
| Database | PostgreSQL 16 |
| Dashboard | Streamlit |
| Containers | Docker & Docker Compose |
| Testing | Pytest |

## Getting Started

### Prerequisites

- Docker Desktop
- Docker Compose
- Git

### 1. Clone the repository

```bash
git clone https://github.com/scibelle/vulnpilot.git
cd vulnpilot
```

### 2. Start the application

```bash
docker compose up --build
```

### 3. Access the services

| Service | URL |
|---|---|
| API documentation | http://localhost:8000/docs |
| API health check | http://localhost:8000/health |
| Dashboard | http://localhost:8501 |

## API Usage

The API currently supports vulnerability finding creation and retrieval.

### Create a finding

**Endpoint:**

```http
POST /api/v1/findings
Content-Type: application/json
```

**Example request:**

```json
{
  "asset_name": "PROD-WEB-01",
  "asset_ip": "192.168.1.10",
  "cve_id": "CVE-2021-44228",
  "title": "Apache Log4j2 Remote Code Execution",
  "severity": "critical",
  "cvss_score": 10.0,
  "epss_score": 0.97,
  "in_kev": true,
  "internet_exposed": true,
  "business_criticality": 100,
  "description": "Simulated finding for VulnPilot",
  "source": "manual"
}
```

### Retrieve findings

```http
GET /api/v1/findings
```

The API returns the registered findings, including their calculated contextual risk scores.

## Project Structure

```text
vulnpilot/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   └── services/
│   ├── tests/
│   └── requirements.txt
├── dashboard/
│   ├── app.py
│   └── requirements.txt
├── data/
├── docs/
├── docker-compose.yml
└── README.md
```

## Testing

Run the backend unit tests:

```bash
docker compose exec api pytest
```

## Security & Data Disclaimer

VulnPilot is an educational and portfolio project currently under active development.

Sample findings and vulnerability data may be simulated. Risk scores are experimental and should not be interpreted as definitive assessments of compromise or organizational risk.

No production security decisions should rely exclusively on the current MVP scoring model.

## Roadmap

- [x] Initial backend and REST API.
- [x] PostgreSQL integration.
- [x] Contextual risk scoring engine.
- [x] Initial dashboard.
- [x] Initial unit tests.
- [ ] EPSS intelligence enrichment.
- [ ] NVD vulnerability enrichment.
- [ ] CISA KEV integration.
- [ ] Nessus and Greenbone/OpenVAS ingestion.
- [ ] MITRE ATT&CK contextual enrichment.
- [ ] Advanced risk analytics and reporting.

## Author

Developed as a cybersecurity engineering portfolio project, exploring vulnerability management, threat intelligence, risk-based prioritization, and security automation.

**Repository:** https://github.com/scibelle/vulnpilot
