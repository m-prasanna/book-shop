# 📚 Microservices-based Bookshop Web Application (DevOps Showcase)

This project is a demonstration of a modern **Microservices Architecture** integrated with a robust **DevOps CI/CD pipeline**. It features a decoupled bookshop system designed to showcase containerization, automated integration, and scalable infrastructure management.

---

## 🚀 Key Features & DevOps Implementation

* **Microservices Architecture:** Independently deployable services (**Book Service** & **Order Service**) built with Python Flask.
* **Containerization:** Full environment consistency achieved by containerizing each service using **Docker**.
* **Orchestration:** Multi-container management and networking using **Docker Compose**.
* **Continuous Integration (CI):** Automated build and validation workflows via **GitHub Actions** on every code push.
* **Database-less Design:** Utilizes in-memory data structures to focus purely on the delivery pipeline and service communication complexity.

---

## 🛠️ Tech Stack & Tools

* **Backend:** Python 3.9, Flask
* **DevOps & Infrastructure:**
    * **Docker:** For creating lightweight, portable containers.
    * **Docker Compose:** For local orchestration and multi-service management.
    * **GitHub Actions:** For Continuous Integration (Automated Image Builds).
* **Version Control:** Git & GitHub

---

## 🏗️ Project Structure

```text
bookshop-devops/
├── .github/workflows/   # CI/CD Pipeline configurations (GitHub Actions)
├── book-service/        # Inventory Management Service (Port: 5001)
│   ├── app.py           # REST API Logic
│   ├── requirements.txt # Python Dependencies
│   └── Dockerfile       # Container definition
├── order-service/       # Order Processing Service (Port: 5002)
│   ├── app.py           # REST API Logic
│   ├── requirements.txt # Python Dependencies
│   └── Dockerfile       # Container definition
└── docker-compose.yml   # Multi-service Orchestration file
