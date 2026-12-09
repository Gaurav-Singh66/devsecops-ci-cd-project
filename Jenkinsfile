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
                sh 'docker build --pull --no-cache -t devsecops-app:build-${BUILD_NUMBER} .'
            }
        }

        stage('Automated Testing') {
            steps {
                sh 'docker run --rm devsecops-app:build-${BUILD_NUMBER} python -m unittest test_app -v'
            }
        }

        stage('Trivy Security Report') {
            steps {
                sh '''
                    docker run --rm \
                    -v /var/run/docker.sock:/var/run/docker.sock \
                    -v trivy-cache:/root/.cache/ \
                    aquasec/trivy:0.77.0 image \
                    --scanners vuln \
                    --severity HIGH,CRITICAL \
                    --exit-code 0 \
                    devsecops-app:build-${BUILD_NUMBER}
                '''
            }
        }

        stage('Trivy Security Gate') {
            steps {
                sh '''
                    docker run --rm \
                    -v /var/run/docker.sock:/var/run/docker.sock \
                    -v trivy-cache:/root/.cache/ \
                    aquasec/trivy:0.77.0 image \
                    --scanners vuln \
                    --severity HIGH,CRITICAL \
                    --ignore-unfixed \
                    --exit-code 1 \
                    devsecops-app:build-${BUILD_NUMBER}
                '''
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