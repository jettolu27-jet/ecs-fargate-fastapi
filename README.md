# FastAPI Microservice (ECS Fargate–ready, Local + CI)

![CI](https://github.com/USER/REPO/actions/workflows/ci.yml/badge.svg)

A production-style **FastAPI** service with tests, Dockerfile, and GitHub Actions CI.
Designed to run locally via Docker Compose and ready to deploy to AWS ECS Fargate (infra not included in this repo).

## Features
- FastAPI app with simple CRUD endpoints
- Pytest unit tests with TestClient
- Dockerfile + docker-compose for local run
- GitHub Actions CI: run tests and build Docker image

## Quickstart (local)
```bash
# run tests
pip install -r app/requirements.txt
pytest -q tests

# run with Docker
docker compose up --build -d
# open http://localhost:8000/docs
```

## Endpoints
- `GET /healthz` → health check
- `POST /items/{item_id}` → create/update item
- `GET /items/{item_id}` → fetch item

## Notes
- For AWS deploy, push the image to ECR and run on ECS Fargate behind an ALB.
- Add IaC (Terraform/CDK) as a separate repo if you want to demo infra skills.


---

## 💡 Project Summary – FastAPI ECS/Fargate Microservice
Designed and implemented a **containerized FastAPI microservice** with RESTful CRUD endpoints and health monitoring, ready for deployment on **AWS ECS Fargate**.  
Built automated CI/CD pipelines using **GitHub Actions** to run **pytest** unit tests and **Docker image builds**, ensuring production-readiness and reliability.  
Includes local `docker-compose` support for rapid development, dependency management via `requirements.txt`, and a clean modular structure aligned with 12-factor app principles.  
Demonstrates strong DevOps skills in **containerization, automation, API design**, and **continuous integration** for scalable cloud-native applications.
