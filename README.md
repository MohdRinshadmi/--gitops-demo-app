# GitOps Demo Application

A containerized Python web application deployed to Kubernetes using GitOps principles, GitHub Actions, Docker Hub, and Argo CD.

## 1. Project Overview

This project demonstrates an automated CI/CD workflow and GitOps-based Kubernetes deployment.

When application code is updated, GitHub Actions builds and publishes a Docker image to Docker Hub. The Kubernetes manifests repository defines the desired deployment state, and Argo CD monitors that repository and synchronizes changes to the Kubernetes cluster.

## 2. Technologies Used

- Python
- Docker
- Git and GitHub
- GitHub Actions
- Docker Hub
- Kubernetes
- Minikube
- Argo CD
- Ubuntu on WSL

## 3. Application Structure

```text
gitops-demo-app/
├── app.py
├── Dockerfile
├── .github/
│   └── workflows/
│       └── ci.yml
└── README.md
```

## 4. Run Locally

Clone the repository:

```bash
git clone <YOUR_APP_REPOSITORY_URL>
cd gitops-demo
```

Build the Docker image:

```bash
docker build -t gitops-demo:v1 .
```

Run the container:

```bash
docker run -d -p 8080:8080 --name gitops-demo gitops-demo:v1
```

Open:

http://localhost:8080

## 5. CI/CD Workflow

The GitHub Actions workflow is located at:

`.github/workflows/ci.yml`

It automates the configured build and publishing steps when the workflow trigger conditions are met.

## 6. Docker Hub

Docker Hub repository:

https://hub.docker.com/r/devopsrinshad/gitops-demo

Example image:

```text
devopsrinshad/gitops-demo:99dc0e0
```

## 7. GitOps Deployment

The Kubernetes deployment configuration is maintained in a separate repository:

`gitops-demo-manifests`

Argo CD monitors the manifests repository and synchronizes changes to Kubernetes.

## 8. Application Version

The project includes a Version 2 application response:

```text
GitOps version 2 successfully deployed!
```

## 9. Related Repository

Kubernetes manifests repository:

<YOUR_MANIFESTS_REPOSITORY_URL>

## 10. Learning Outcomes

- Building Docker images
- Publishing images to Docker Hub
- Automating workflows using GitHub Actions
- Deploying applications to Kubernetes
- Managing deployments using Argo CD
- Understanding GitOps synchronization

