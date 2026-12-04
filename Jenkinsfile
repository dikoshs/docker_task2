pipeline {
    agent any
    triggers { pollSCM('H/2 * * * *') }
    options { disableConcurrentBuilds() }
    environment {
        COMPOSE = 'docker compose -p ci -f docker-compose.test.yml'
    }
    stages {
        stage('Build') {
            steps { sh '$COMPOSE build tests' }
        }
        stage('Lint') {
            steps { sh '$COMPOSE run --rm --no-deps tests sh -c "ruff check . && ruff format --check ."' }
        }
        stage('Test') {
            steps { sh '$COMPOSE run --name ci-tests tests' }
        }
    }
    post {
        always {
            sh 'rm -f report.xml; docker cp ci-tests:/srv/report.xml report.xml || true'
            junit testResults: 'report.xml', allowEmptyResults: true
            sh 'docker rm -f ci-tests || true; $COMPOSE down -v'
        }
    }
}