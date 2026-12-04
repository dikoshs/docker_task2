pipeline {
    agent any
    triggers { pollSCM('H/2 * * * *') }
    options { disableConcurrentBuilds() }
    environment {
        PATH = "C:\\Windows\\System32;C:\\Windows;C:\\Users\\admin\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin;${env.PATH}"
        COMPOSE = 'docker compose -p ci -f docker-compose.test.yml'
    }
    stages {
        stage('Build') {
            steps { bat '%COMPOSE% build tests' }
        }
        stage('Lint') {
            steps { bat '%COMPOSE% run --rm --no-deps tests sh -c "ruff check . && ruff format --check ."' }
        }
        stage('Test') {
            steps { bat '%COMPOSE% run --name ci-tests tests' }
        }
    }
    post {
        always {
            bat 'if exist report.xml del report.xml'
            bat 'docker cp ci-tests:/srv/report.xml report.xml || exit /b 0'
            junit testResults: 'report.xml', allowEmptyResults: true
            bat 'docker rm -f ci-tests || exit /b 0'
            bat '%COMPOSE% down -v'
        }
    }
}