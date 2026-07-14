# Production deployment guide

## Overview
This project can be deployed as a containerized application with:
- a FastAPI backend
- a static frontend served by Nginx
- Docker Compose for local or server-based orchestration
- GitHub Actions for deployment to AWS EC2

## Prerequisites
- Docker and Docker Compose installed on the target host
- An AWS EC2 instance with Docker enabled
- SSH access to the EC2 instance
- GitHub repository secrets configured:
  - EC2_HOST
  - EC2_USERNAME
  - EC2_PRIVATE_KEY

## Environment variables
Copy [.env.example](.env.example) to .env and update the values before deployment.

## Local production-like run
```bash
docker compose up --build -d
```

Then open:
- http://localhost for the frontend
- http://localhost:8000/health for the API health endpoint

## AWS EC2 deployment
1. Launch an Ubuntu EC2 instance.
2. Install Docker and Docker Compose.
3. Add the server SSH key to GitHub repository secrets.
4. Push to the main branch to trigger the GitHub Actions workflow.
5. The workflow will build the app and deploy it to the EC2 instance.

## Health monitoring
The backend provides:
- /health
- /health/live
- /health/ready

## Automatic restart
Docker Compose is configured with restart: always so the containers restart automatically after crashes or host reboots.

## Production notes
- The frontend is served by Nginx and proxies API requests to the backend container.
- Logs are emitted to stdout for cloud/container monitoring.
- The app uses environment-based configuration so secrets stay out of source control.
