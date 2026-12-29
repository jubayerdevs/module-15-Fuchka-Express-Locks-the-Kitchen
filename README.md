
# 🔐 Module 15 Assignment: Fuchka Express Locks the Kitchen

![DevOps](https://img.shields.io/badge/DevOps-CI%2FCD-blue)
![Jenkins](https://img.shields.io/badge/CI%2FCD-Jenkins-red)
![Docker](https://img.shields.io/badge/Container-Docker-blue)
![Security](https://img.shields.io/badge/Security-DevSecOps-green)
![OPA](https://img.shields.io/badge/Policy-OPA%20%2F%20Conftest-purple)
![Platform](https://img.shields.io/badge/Platform-Ubuntu-orange)

## 📌 Project Overview

Fuchka Express is expanding its cloud-native infrastructure, but with growth comes new challenges:

- An AWS secret key was discovered in Git history.
- A customer experienced a 500 Internal Server Error after a code change.
- Application performance degraded during high traffic.
- The development team needs stronger security and deployment policies.

This assignment focuses on implementing DevSecOps practices, securing CI/CD pipelines, enforcing infrastructure policies, and introducing AI-assisted application monitoring.

**Objective:** Build a secure, reliable, and automated CI/CD pipeline using Jenkins and open-source tools in an Ubuntu-based local environment.

---

## 🎯 Assignment Missions

### Mission 1: Secret Scanning and Git Security

**Objective:** Prevent sensitive information from entering the Git repository and CI/CD pipeline.

Implementation:

- Integrate Gitleaks for detecting exposed secrets.
- Use TruffleHog to scan Git history.
- Configure Git pre-commit hooks.
- Detect accidentally committed API keys, passwords, and tokens.
- Prevent insecure code from proceeding through the pipeline.

**Expected Outcome:**

Sensitive information is detected before it reaches the build and deployment stages.

### Mission 2: Jenkins Credentials and Secure Pipeline

**Objective:** Secure Jenkins pipelines and protect sensitive credentials.

Implementation:

- Store credentials securely in Jenkins Credentials Manager.
- Use Jenkins environment variables and credential bindings.
- Mask sensitive information in console output.
- Avoid hardcoding passwords, API keys, and tokens.
- Implement secure pipeline execution.

**Expected Outcome:**

Credentials remain protected and are not exposed in source code or Jenkins build logs.

### Mission 3: Policy as Code with OPA and Conftest

**Objective:** Enforce security and deployment policies automatically.

Implementation:

- Integrate Open Policy Agent (OPA).
- Use Conftest to validate configuration files.
- Write Rego policies for deployment rules.
- Validate Docker and Kubernetes configuration files.
- Reject configurations that violate defined security policies.

**Expected Outcome:**

Only configurations that satisfy the defined policies are allowed to proceed.

### Mission 4: AI Food Inspector and Pipeline Quality Gate

**Objective:** Introduce automated application quality checks before deployment.

Implementation:

- Introduce an AI-assisted inspection stage.
- Analyze application health and build/test results.
- Run automated tests before deployment.
- Detect potential application failures.
- Prevent deployment when critical quality checks fail.

**Expected Outcome:**

The pipeline identifies potential issues before deployment and improves application reliability.

---

## 🏗️ Project Architecture

```mermaid
flowchart TD
    A[Developer] --> B[Git Repository]
    B --> C[Pre-Commit Hook]
    C --> D[Gitleaks]
    D --> E[Jenkins Pipeline]

    E --> F[TruffleHog Scan]
    F --> G[Credentials Validation]
    G --> H[Build Application]
    H --> I[Automated Tests]

    I --> J[OPA / Conftest]
    J --> K[AI Food Inspector]
    K --> L{All Checks Passed?}

    L -->|Yes| M[Docker Build]
    M --> N[Deployment]
    L -->|No| O[Pipeline Failed]
```

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Ubuntu Linux | Local development environment |
| Git & GitHub | Version control |
| Gitleaks | Secret detection |
| TruffleHog | Git history secret scanning |
| Git Hooks | Pre-commit security checks |
| Jenkins | CI/CD automation |
| Docker | Application containerization |
| Jenkins Credentials | Secure credential management |
| OPA | Policy enforcement |
| Conftest | Configuration validation |
| Rego | Policy definition |
| AI Inspector | Automated quality analysis |

---

## 📂 Suggested Repository Structure

```text
fuchka-express-module-15/
│
├── .githooks/
│   └── pre-commit
│
├── .github/
│   └── workflows/
│
├── security/
│   ├── gitleaks.toml
│   └── trufflehog-scan.sh
│
├── jenkins/
│   └── Jenkinsfile
│
├── policies/
│   ├── docker.rego
│   └── kubernetes.rego
│
├── tests/
│   └── test-results/
│
├── ai-inspector/
│   └── inspector.sh
│
├── docker-compose.yml
│
├── README.md
│
└── .gitignore
```

*Note: This is a suggested repository structure. Adjust it according to the actual files implemented in your project.*

---

## 🔒 Security Best Practices

1. Never commit API keys, passwords, or private tokens.
2. Run secret scanning before building Docker images.
3. Use Jenkins Credentials Manager for sensitive information.
4. Enable Git pre-commit hooks.
5. Scan the complete Git history for exposed secrets.
6. Validate deployment configurations using OPA and Conftest.
7. Run automated tests before deployment.
8. Never print sensitive credentials in Jenkins logs.

**Important:** If a real credential is exposed in Git history, revoke or rotate it. Removing it from the latest commit does not make the exposed credential safe.

---

## 🚀 Running the Project Locally

This project is designed for an Ubuntu-based local DevOps lab.

### Prerequisites

- Ubuntu Linux
- Git
- Docker
- Jenkins
- Gitleaks
- TruffleHog
- Conftest
- Open Policy Agent



## 📊 Expected Results

| Mission | Expected Result |
|---|---|
| Mission 1 | Secret scanning and Git security |
| Mission 2 | Secure Jenkins credentials |
| Mission 3 | Automated policy validation |
| Mission 4 | AI-assisted inspection and automated quality gates |

---

## 🎓 Learning Outcomes

Through this assignment, I gained practical experience with:

- DevSecOps implementation.
- Git security and secret management.
- Jenkins pipeline security.
- Automated security scanning.
- Infrastructure and configuration policy enforcement.
- OPA and Rego policy development.
- Automated testing and deployment quality gates.
- AI-assisted DevOps workflows.

---

## 👨‍💻 Author

**Jubayer Ahmed**

Senior Software Developer | .NET Developer | DevOps Learner

- GitHub: [@jubayerdevs](https://github.com/jubayerdevs)
- Location: Bangladesh

---

## ⭐ Acknowledgement

This project is part of my DevOps learning journey and practical assignment work.

**Module 15: Fuchka Express Locks the Kitchen 🔐**

Building secure pipelines. Automating quality checks. Delivering reliable applications.
