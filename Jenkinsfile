
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out source code'
                checkout scm
            }
        }

        stage('Build') {
            steps {
                sh 'python3 --version'
                sh 'python3 -m py_compile app.py'
                echo 'Python application build successful'
            }
        }

        stage('Test') {
            steps {
                sh 'python3 -m unittest -v'
            }
        }

        stage('Docker Build') {
            steps {
                sh 'docker build -t day7-python-app:latest .'
            }
        }

        stage('Docker Deploy') {
            steps {
                sh '''
                    docker rm -f day7-container || true
                    docker run -d --name day7-container \
                    -p 5000:5000 day7-python-app:latest
                '''
            }
        }

        stage('Verify Deployment') {
            steps {
                sh 'docker ps'
                sh 'curl -f http://localhost:5000/'
                sh 'curl -f http://localhost:5000/health'
            }
        }
    }

    post {
        success {
            echo 'Day 7 Pipeline Successful!'
        }
        failure {
            echo 'Day 7 Pipeline Failed!'
        }
    }
}


