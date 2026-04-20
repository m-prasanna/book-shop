📚 Microservices-based Bookshop Web Application (DevOps Project)
This project demonstrates a modern Microservices Architecture integrated with a robust DevOps CI/CD pipeline. The application is a Bookshop system designed to be scalable, containerized, and automatically tested using industry-standard DevOps tools.

🚀 Key Features & DevOps Implementation
Microservices Architecture: Decoupled services (Book Service & Order Service) built using Python Flask.

Containerization: Each service is containerized using Docker for environment consistency.

Orchestration: Multi-container deployment managed by Docker Compose.

CI/CD Pipeline: Automated build and test workflows using GitHub Actions.

No-DB Design: Uses in-memory data structures to focus purely on infrastructure and delivery logic.

🛠️ Tech Stack & Tools
Backend: Python, Flask

DevOps & Infrastructure: * Docker: Containerization of services.

Docker Compose: Local multi-container orchestration.

GitHub Actions: Continuous Integration (CI).

Version Control: Git & GitHub

🏗️ Project Structure
Plaintext
bookshop-devops/
├── .github/workflows/   # CI/CD Pipeline configurations
├── book-service/        # Handles book inventory (Port: 5001)
│   ├── app.py           # Logic for Book API
│   └── Dockerfile       # Container build instructions
├── order-service/       # Handles customer orders (Port: 5002)
│   ├── app.py           # Logic for Order API
│   └── Dockerfile       # Container build instructions
└── docker-compose.yml   # Local orchestration file
⚙️ How to Run Locally
Prerequisites
Docker & Docker Compose installed.

Steps
Clone the repository:

Bash
git clone <your-repository-url>
cd bookshop-devops
Build and run the containers:

Bash
docker-compose up --build
Access the services:

Book Service: http://localhost:5001/books

Order Service: http://localhost:5002/orders

📈 DevOps Skills Demonstrated
Container Strategy: Writing optimized Dockerfiles for microservices.

Infrastructure as Code (Basic): Defining environment and services via YAML.

Automated Testing: Triggering builds automatically on every code push.

Service Isolation: Ensuring services can run, scale, and fail independently.
