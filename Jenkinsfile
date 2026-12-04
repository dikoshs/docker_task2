pipeline {
    agent any

    options {
        skipDefaultCheckout()
    }

    triggers {
        pollSCM('H/2 * * * *')
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install') {
            steps {
                bat '''
                    "C:\\Users\\admin\\AppData\\Local\\Programs\\Python\\Python313\\python.exe" -m venv .venv
                    if errorlevel 1 exit /b 1
                    .venv\\Scripts\\python.exe -m pip install -r requirements-dev.txt
                '''
            }
        }

        stage('Lint') {
            steps {
                bat '.venv\\Scripts\\python.exe -m ruff check .'
            }
        }

        stage('Test') {
            steps {
                bat '.venv\\Scripts\\python.exe -m pytest --junitxml=report.xml'
            }
        }
    }

    post {
        always {
            junit testResults: 'report.xml', allowEmptyResults: true
        }
    }
}