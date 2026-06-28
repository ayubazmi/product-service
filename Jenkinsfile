pipeline {
    agent any

    environment {
        SERVICE_NAME = "product-service"
        IMAGE_NAME   = "shopflow/product-service"
        IMAGE_TAG    = "${BUILD_NUMBER}"
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                dir('product-service') {
                    sh "docker build -t ${IMAGE_NAME}:${IMAGE_TAG} -t ${IMAGE_NAME}:latest ."
                }
            }
        }

        stage('Run Tests') {
            steps {
                dir('product-service') {
                    sh '''
                        docker run --rm \
                          -e DATABASE_URL=sqlite:///./test.db \
                          ${IMAGE_NAME}:${IMAGE_TAG} \
                          python -c "from app.main import app; print('Import OK')"
                    '''
                }
            }
        }

        stage('Deploy') {
            steps {
                dir('product-service') {
                    sh "docker compose down --remove-orphans || true"
                    sh "docker compose up -d --build"
                    sh "docker compose ps"
                }
            }
        }

        stage('Health Check') {
            steps {
                sh '''
                    sleep 10
                    curl -f http://localhost:8002/health || exit 1
                    echo "Product Service is healthy!"
                '''
            }
        }
    }

    post {
        success {
            echo "Product Service deployed! Build #${BUILD_NUMBER}"
        }
        failure {
            sh "docker compose logs --tail=50 || true"
        }
    }
}
