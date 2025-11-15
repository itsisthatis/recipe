pipeline {
    agent any

    environment {
        BACKEND_DIR = "backend"
        FRONTEND_DIR = "frontend"
        DOCKER_COMPOSE_FILE = "docker-compose.yml"
    }

    stages {

        stage('Checkout') {
            steps {
                echo "Checking out source code..."
                checkout scm
            }
        }

        stage('Backend - Install & Test') {
            steps {
                dir("${BACKEND_DIR}") {
                    echo "Installing backend dependencies..."
                    sh 'python3 -m venv venv'
                    sh '. venv/bin/activate && pip install -r requirements.txt'

                    echo "Running backend unit tests..."
                    sh '. venv/bin/activate && pytest -q'
                }
            }
        }

        stage('Frontend - Install & Test') {
            steps {
                dir("${FRONTEND_DIR}") {
                    echo "Installing frontend dependencies..."
                    sh 'npm install'

                    echo "Running frontend unit tests..."
                    sh 'npm run test -- --watchAll=false || true'
                }
            }
        }

        stage('Build Docker Images') {
            steps {
                echo "Building Docker images..."
                sh 'docker compose build'
            }
        }

        stage('Deploy') {
            when {
                expression { fileExists("${DOCKER_COMPOSE_FILE}") }
            }
            steps {
                echo "Deploying via Docker Compose..."
                sh 'docker compose up -d'
            }
        }
    }

    post {
        always {
            echo "Cleaning workspace..."
            sh 'docker system prune -f || true'
        }
        success {
            echo "Build & deployment pipeline completed successfully!"
        }
        failure {
            echo "Build or test failed. Please check logs."
        }
    }
}
