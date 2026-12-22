# Enterprise Cloud DevOps Platform

A practical project where I built a task management application and worked on taking it from my local machine towards a cloud-based environment using AWS and DevOps tools.

The idea was to bring different technologies together and understand how a real application is developed, tested, packaged, and prepared for deployment.

I used Docker to package the application, GitHub Actions to automate testing and building, and Terraform to create reusable AWS infrastructure. I also worked with AWS services to connect the application with a PostgreSQL database securely.

During development, I faced different technical challenges and used AI tools such as GitHub Copilot to help debug errors, troubleshoot problems, and understand possible solutions. I tested changes and learned along the way.

## Project Architecture

```text
Developer
    |
    v
GitHub Repository
    |
    v
GitHub Actions
    |
    +---- Automated Tests
    |
    +---- Docker Build
              |
          Trivy Scan
              |
              v
          Amazon ECR
              |
              v
          AWS VPC
              |
              v
     Application Load Balancer
              |
              v
          EC2 Instance
          (Flask API)
              |
              v
       Amazon RDS
        PostgreSQL
```

## Technologies Used

- AWS: EC2, VPC, RDS, ALB, ECR, IAM, Secrets Manager, SSM
- Terraform
- Python and Flask
- PostgreSQL and SQLite
- Docker and Docker Compose
- GitHub Actions
- Pytest
- Trivy
- Linux and Gunicorn

## Main Features

- Task management REST API
- Database integration and migrations
- Docker-based application packaging
- Automated testing and CI/CD
- Docker image security scanning
- Modular AWS infrastructure using Terraform
- Secure application and database configuration

## AI-Assisted Development

Used GitHub Copilot to assist with debugging, troubleshooting, understanding errors, and finding solutions during development.

---

*Built through practical experience, experimentation, troubleshooting, and continuous learning.*