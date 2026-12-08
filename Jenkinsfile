pipeline {
    agent any

    options {
        skipDefaultCheckout()
    }

    stages {
        stage('Checkout Code') {
            steps {
                checkout scm
            }
        }

        stage('Verify Environment') {
            steps {
                sh 'git --version'
                sh 'docker --version'
                sh 'docker buildx version'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t devsecops-app:build-${BUILD_NUMBER} .'
            }
        }

        stage('Automated Testing') {
            steps {
                sh 'docker run --rm devsecops-app:build-${BUILD_NUMBER} python -m unittest test_app -v'
            }
        }
    }

    post {
        success {
            echo 'Pipeline completed successfully!'
        }

        failure {
            echo 'Pipeline failed!'
        }
    }
}