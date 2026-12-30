# AWS Cost Detective

> AI-powered AWS cloud cost optimization platform

---

## Overview

AWS Cost Detective is an intelligent platform that analyzes your AWS infrastructure spend, identifies waste, and delivers actionable optimization recommendations — powered by AI. It connects to your AWS account via Boto3, processes cost and usage data, and surfaces insights through a clean React dashboard backed by a FastAPI service.

---

## Problem Statement

AWS bills are complex. Teams routinely overspend on idle resources, oversized instances, forgotten snapshots, and suboptimal pricing models (On-Demand vs Reserved vs Spot). Without continuous analysis, cloud waste compounds silently. AWS Cost Detective automates the detection and explanation of that waste so engineering and finance teams can act fast.

---

## Technology Stack

| Layer | Technology |
|---|---|
| Frontend | React, TypeScript |
| Backend API | Python, FastAPI |
| AWS Integration | Boto3 (AWS SDK for Python) |
| AI / LLM | OpenAI API |
| Database | PostgreSQL |
| Auth | JWT |

---

## Planned Features

- AWS account connection via IAM role or access keys
- Cost & usage data ingestion from AWS Cost Explorer
- AI-generated plain-English cost anomaly explanations
- Resource-level waste detection (EC2, RDS, S3, EBS, Lambda)
- Rightsizing and Reserved Instance recommendations
- Historical cost trend visualization
- Multi-account support
- Exportable optimization reports

---

## Development Roadmap

### Phase 1 — Foundation
- [ ] Project scaffolding and CI setup
- [ ] FastAPI application skeleton with health check
- [ ] PostgreSQL schema and migrations
- [ ] AWS Cost Explorer data ingestion pipeline

### Phase 2 — Analysis Engine
- [ ] Cost anomaly detection logic
- [ ] Resource utilization analysis (EC2, RDS, S3)
- [ ] Rightsizing recommendation engine
- [ ] OpenAI integration for natural-language summaries

### Phase 3 — Frontend
- [ ] React app scaffold with routing
- [ ] Dashboard with cost overview charts
- [ ] Recommendations view
- [ ] Account settings and IAM configuration UI

### Phase 4 — Production Readiness
- [ ] Authentication and multi-user support
- [ ] Multi-account AWS support
- [ ] Scheduled cost report emails
- [ ] Deployment configuration (Docker, AWS ECS)

---

## License

MIT — see [LICENSE](./LICENSE)
