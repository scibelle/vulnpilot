# VulnPilot Architecture

A modular monolith composed of:
- FastAPI API layer
- ingestion and normalization services
- threat-intelligence enrichment services
- deterministic risk scoring engine
- PostgreSQL persistence
- Streamlit dashboard

The dashboard consumes the API; it does not access the database directly.
