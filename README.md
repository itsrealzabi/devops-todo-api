# DevOps Todo API - Cloud-Native Deployment

End-to-end Cloud-Native CI/CD, Terraform, Ansible, Kubernetes, Monitoring, and DevSecOps implementation for a Python Flask Todo REST API.

## Team Members
- Zohaib Ali (SE-0020) - GitHub: itsrealzabi
- Farwa (SE-0022) - GitHub: syedaumayfarwa1214
- Tayyab - Team Collaborator

## Repository Structure
- app/ - Flask Todo REST API source code
- tests/ - Pytest unit test suite (5 passing tests)
- terraform/ - Modular AWS Infrastructure as Code (VPC, Subnet, SG, EC2)
- ansible/ - Server configuration & idempotent Docker deployment role
- k8s/ - Kubernetes manifests (Deployment, Service, ConfigMap, Secret, Ingress, HPA)
- monitoring/ - Prometheus scrape config, alert rules, and Grafana Compose stack
- .github/workflows/ - GitHub Actions CI/CD with Semgrep SAST & Trivy image scanning

## Quick Start
- Run locally: docker compose up -d --build
- Validate Terraform: cd terraform && terraform init -backend=false && terraform validate
- Monitoring Stack: cd monitoring && docker compose -f docker-compose.monitoring.yml up -d
