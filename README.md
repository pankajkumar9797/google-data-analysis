# Data Intelligence Platform (ADK)

> AI-powered data intelligence platform built with Google Agent Development Kit

## Project Structure

```
data-intelligence-platform/
│
├── README.md                          # This file
├── pyproject.toml                     # Project dependencies & build config
├── .env.example                       # Environment variable template
│
├── docs/                              # Documentation
│   ├── architecture/
│   │   ├── overview.md               # System architecture overview
│   │   ├── agents.md                 # Agent design documentation
│   │   ├── tools.md                  # Tools specification
│   │   └── deployment.md             # Deployment guide
│   ├── api/                          # API documentation
│   │   └── openapi.yaml              # OpenAPI specification
│   └── modules/                      # Module documentation
│       ├── agents.md                 # Agents module
│       ├── tools.md                  # Tools module
│       ├── services.md               # Services module
│       ├── api.md                    # API module
│       └── infrastructure.md         # Infrastructure module
│
├── src/                               # Source code
│   └── data_intelligence/            # Main package
│       ├── __init__.py
│       │
│       ├── agents/                   # ADK Agent definitions
│       │   ├── __init__.py
│       │   ├── orchestrator.py       # Root orchestrator agent
│       │   ├── ingestion.py          # Data ingestion agent
│       │   ├── catalog.py            # Catalog discovery agent
│       │   ├── query.py              # Query & analytics agent
│       │   ├── mlops.py              # ML operations agent
│       │   ├── governance.py         # Governance agent
│       │   └── workflows/            # Workflow agents
│       │       ├── __init__.py
│       │       ├── etl_pipeline.py   # SequentialAgent for ETL
│       │       ├── batch_processor.py # ParallelAgent for batch
│       │       └── quality_monitor.py # LoopAgent for monitoring
│       │
│       ├── tools/                    # Agent tools (function definitions)
│       │   ├── __init__.py
│       │   ├── ingestion_tools.py    # create_connector, upload_file, etc.
│       │   ├── catalog_tools.py      # search_datasets, get_schema, etc.
│       │   ├── query_tools.py        # text_to_sql, execute_sql, etc.
│       │   ├── mlops_tools.py        # train_model, deploy_model, etc.
│       │   ├── governance_tools.py   # get_audit_logs, check_pii, etc.
│       │   └── base.py               # Base tool utilities
│       │
│       ├── services/                 # Business logic layer
│       │   ├── __init__.py
│       │   ├── ingestion_service.py  # Ingestion business logic
│       │   ├── catalog_service.py    # Catalog business logic
│       │   ├── query_service.py      # Query execution logic
│       │   ├── mlops_service.py      # ML operations logic
│       │   └── governance_service.py # Governance logic
│       │
│       ├── clients/                  # External service clients
│       │   ├── __init__.py
│       │   ├── ingestion_api.py      # Ingestion API client
│       │   ├── catalog_api.py        # Catalog API client
│       │   ├── query_engine.py       # Presto/Trino client
│       │   ├── model_registry.py     # Model registry client
│       │   ├── feature_store.py      # Feature store client
│       │   └── event_bus.py          # Kafka client
│       │
│       ├── api/                      # REST API layer
│       │   ├── __init__.py
│       │   ├── main.py               # FastAPI application
│       │   ├── routes/
│       │   │   ├── __init__.py
│       │   │   ├── agents.py         # Agent interaction endpoints
│       │   │   ├── health.py         # Health check endpoints
│       │   │   └── webhooks.py       # Webhook handlers
│       │   ├── middleware/
│       │   │   ├── __init__.py
│       │   │   ├── auth.py           # Authentication middleware
│       │   │   ├── logging.py        # Request logging
│       │   │   └── rate_limit.py     # Rate limiting
│       │   └── schemas/
│       │       ├── __init__.py
│       │       ├── requests.py       # Request models
│       │       └── responses.py      # Response models
│       │
│       ├── core/                     # Core utilities
│       │   ├── __init__.py
│       │   ├── config.py             # Configuration management
│       │   ├── logging.py            # Logging setup
│       │   ├── exceptions.py         # Custom exceptions
│       │   └── constants.py          # Constants & enums
│       │
│       └── observability/            # Monitoring & tracing
│           ├── __init__.py
│           ├── metrics.py            # Prometheus metrics
│           ├── tracing.py            # Jaeger/OpenTelemetry tracing
│           └── health.py             # Health check utilities
│
├── tests/                            # Test suite
│   ├── __init__.py
│   ├── conftest.py                   # Pytest fixtures
│   ├── unit/                         # Unit tests
│   │   ├── agents/
│   │   ├── tools/
│   │   └── services/
│   ├── integration/                  # Integration tests
│   │   ├── test_agent_routing.py
│   │   └── test_tool_execution.py
│   └── e2e/                          # End-to-end tests
│       └── test_conversation_flows.py
│
├── infrastructure/                   # Infrastructure as Code
│   ├── terraform/                    # Terraform configs
│   │   ├── main.tf
│   │   ├── variables.tf
│   │   ├── outputs.tf
│   │   └── modules/
│   │       ├── gke/                  # GKE cluster
│   │       ├── vertex-ai/            # Vertex AI resources
│   │       ├── storage/              # GCS buckets
│   │       └── networking/           # VPC & networking
│   ├── kubernetes/                   # Kubernetes manifests
│   │   ├── base/
│   │   │   ├── namespace.yaml
│   │   │   ├── configmap.yaml
│   │   │   └── secrets.yaml
│   │   ├── agents/                   # Agent deployments
│   │   │   └── deployment.yaml
│   │   └── monitoring/               # Monitoring stack
│   │       ├── prometheus.yaml
│   │       └── grafana.yaml
│   └── docker/
│       ├── Dockerfile                # Main application
│       └── docker-compose.yaml       # Local development
│
├── scripts/                          # Utility scripts
│   ├── setup.sh                      # Development setup
│   ├── deploy.sh                     # Deployment script
│   ├── test.sh                       # Run tests
│   └── generate_docs.sh              # Generate documentation
│
└── diagrams/                         # Architecture diagrams
    ├── platform_architecture.puml    # Original architecture
    ├── adk_architecture.puml         # ADK integration
    └── generated/                    # Generated images
        └── .gitkeep
```

---

## Modules Overview

| Module | Purpose | Documentation |
|--------|---------|---------------|
| **agents** | ADK agent definitions (Orchestrator + 5 specialized + 3 workflow) | [docs/modules/agents.md](docs/modules/agents.md) |
| **tools** | Function tools that agents use to interact with platform services | [docs/modules/tools.md](docs/modules/tools.md) |
| **services** | Business logic layer between tools and external clients | [docs/modules/services.md](docs/modules/services.md) |
| **clients** | HTTP/gRPC clients for external platform services | [docs/modules/services.md](docs/modules/services.md) |
| **api** | FastAPI REST endpoints for agent interaction | [docs/modules/api.md](docs/modules/api.md) |
| **core** | Configuration, logging, exceptions, constants | — |
| **observability** | Metrics, tracing, health checks | — |
| **infrastructure** | Terraform, Kubernetes, Docker configs | [docs/modules/infrastructure.md](docs/modules/infrastructure.md) |

---

## Quick Start

```bash
# Clone repository
git clone https://github.com/your-org/data-intelligence-platform.git
cd data-intelligence-platform

# Setup environment
cp .env.example .env
# Edit .env with your configuration

# Install dependencies
pip install -e ".[dev]"

# Run locally
python -m data_intelligence.api.main

# Run tests
pytest tests/ -v
```

---

## Technology Stack

| Layer | Technology |
|-------|------------|
| **AI Agents** | Google ADK, Gemini 2.0 |
| **Runtime** | Vertex AI Agent Engine |
| **API** | FastAPI, Pydantic |
| **Data** | BigQuery, Cloud Storage |
| **Infrastructure** | GKE, Terraform |
| **Observability** | Prometheus, Jaeger, Grafana |

---

## Documentation

- [Architecture Overview](docs/architecture/overview.md)
- [Agent Design](docs/architecture/agents.md)
- [Deployment Guide](docs/architecture/deployment.md)
- [API Reference](docs/api/openapi.yaml)
