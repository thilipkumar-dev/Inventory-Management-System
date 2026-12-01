pipeline {
    agent any

    parameters {
        choice(
            name: 'APP_ENV',
            choices: ['development', 'staging', 'production'],
            description: 'Select deployment environment'
        )

        string(
            name: 'VERSION',
            defaultValue: '1.0.0',
            description: 'Application version'
        )

        booleanParam(
            name: 'RUN_TESTS',
            defaultValue: true,
            description: 'Run automated tests'
        )

        choice(
            name: 'DEPLOY_REGION',
            choices: ['ap-south-1', 'us-east-1'],
            description: 'Select deployment region'
        )
    }

    environment {
        PYTHON = 'C:/Users/Thilipkumar/AppData/Local/Python/pythoncore-3.15-64/python.exe'
    }

    options {
        timestamps()
        buildDiscarder(logRotator(
            numToKeepStr: '20',
            artifactNumToKeepStr: '10'
        ))
        skipDefaultCheckout(true)
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
                echo 'Source code checked out successfully'
            }
        }

        stage('Validate Python') {
            steps {
                bat '"%PYTHON%" --version'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '"%PYTHON%" -m pip install -r requirements.txt'
            }
        }

        stage('Application Validation') {
            steps {
                bat '''
                    "%PYTHON%" -c "from app import create_app; app=create_app(); response=app.test_client().get('/health'); assert response.status_code == 200; print('Application health check passed')"
                '''
            }
        }

        stage('Build Configuration') {
            steps {
                echo "Environment: ${params.APP_ENV}"
                echo "Version: ${params.VERSION}"
                echo "Region: ${params.DEPLOY_REGION}"
                echo "Run Tests: ${params.RUN_TESTS}"
            }
        }

        stage('Run Automated Tests') {
            when {
                expression {
                    return params.RUN_TESTS
                }
            }
            steps {
                bat '''
                    if not exist reports mkdir reports
                    "%PYTHON%" -m pytest -v tests --junitxml=reports/test-results.xml
                '''
            }
        }

        stage('Deployment Configuration') {
            steps {
                echo "Preparing deployment configuration..."
                echo "Environment: ${params.APP_ENV}"
                echo "Application Version: ${params.VERSION}"
                echo "Target Region: ${params.DEPLOY_REGION}"
                echo "Deployment configuration prepared successfully."
            }
        }
    }

    post {
        always {
            junit(
                testResults: 'reports/test-results.xml',
                allowEmptyResults: true
            )

            archiveArtifacts(
                artifacts: 'reports/test-results.xml',
                allowEmptyArchive: true
            )

            echo 'Pipeline execution completed.'
        }

        success {
            echo 'SUCCESS: Inventory Management CI Pipeline completed!'
        }

        failure {
            echo 'FAILURE: Please check the Jenkins console output.'
        }
    }
}
