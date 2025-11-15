<!-- 

Recipe Search Application
Find the Recipes of food items from the given problem statement

Output Screenshots:
1. SearchPage (Frontend)
2. SearchResult (Frontend)
3. SortingSearch (Frontend) - Sorts by cook time
4. Biryani Filter (Frontend)
5. Pizza with instructions
6. SwaggerDocumentation - API Documentation

Tech Stacks:
Frontend: React (Vite)
Backend: FastAPI (Python 3.11)
Database: SQLite (in-memory)
Containerization: Docker, Docker Compose
CI/CD: Jenkins pipeline

CI/CD with Jenkins:
This project includes a Jenkinsfile for automated CI/CD.

Pipeline Stages:
1. Checkout from source control
2. Backend setup and unit testing (pytest)
3. Frontend setup and unit testing (Vitest)
4. Docker image builds for both services
5. Optional deployment using Docker Compose

Run Manually:
1. Open Jenkins → New Pipeline Job → Point to this repo.
2. In job config → "Build using pipeline script from SCM".
3. Trigger with webhook or manual build.

Steps to run application directly via docker:
1. Build containers: docker compose build
2. Start containers: docker compose up 

Alternate steps to run without docker:

1. Open two terminals
a. Run below backend commands in one terminal, wait for application status.
b. Run below frontend commands in another terminal and follow frontend local host URL.

Run backend (seperate funtionality for Testing)
1. cd backend
2. uvicorn app.main:app --reload

API: http://localhost:8000/docs

Run frontend (seperate Functionality for Testing)
cd frontend
npm install
npm run dev

Frontend: http://localhost:5173

Core Functionalities:

Backend:
1. Load recipes from external dataset (`/admin/load-recipes`)
2. Search by name or cuisine (`/recipes/search`)
3. Fetch by ID (`/recipes/{id}`)
4. Global exception handling and structured logging
5. In-memory database for fast performance

Frontend:
1. Search bar with live query handling
2. Sort by cook time
3. Filter by tags
4. Responsive UI built with React and Vite

Design & Architecture Summary:

1. The backend follows a modular design separating configuration, database, and business logic layers (CRUD, loader, search).
2. The frontend communicates through a REST proxy and maintains clear component separation.
3. The solution is containerized.

NFRs & Trade-offs:
1. Scalability: Stateless backend, No persistent DB
2. Latency: In-memory search, Data lost on restart
3. Availability: Multi-replica-ready, Single instance by default
4. Observability: Logging + error handling, No monitoring yet
5. Maintainability: Modular code, Slightly verbose
6. Performance: FTS5 + caching-ready, Limited dataset

SOLID Principlels and Best Practices:
1. The backend code adheres to SOLID principles: each module (loader, crud, search) has a single responsibility and dependency injection is used for DB sessions. 
2. The design is extensible and open to new integrations.

Testing:
1. cd Backend/tests
2. pytest -q

Frontend tests:
1. npm run test

-->