
pipeline {
    agent any

    parameters {
        choice(
            name: 'APP_ENV',
            choices: ['development', 'staging', 'production'],
            description: 'Select application environment'
        )

        string(
            name: 'VERSION',
            defaultValue: '1.0.0',
            description: 'Enter application version'
        )

        booleanParam(
            name: 'RUN_TESTS',
            defaultValue: true,
            description: 'Enable or disable automated tests'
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

        buildDiscarder(
            logRotator(
                numToKeepStr: '20',
                artifactNumToKeepStr: '10'
            )
        )

        skipDefaultCheckout(true)
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm

                echo 'GitHub source code downloaded successfully'
            }
        
        stage('Validate Python') {
            steps {
                bat '''
                "%PYTHON%" --version
                '''
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '''
                "%PYTHON%" -m pip install -r requirements.txt
                '''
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
                echo "Run Tests: ${params.RUN_TESTS}"
                echo "Region: ${params.DEPLOY_REGION}"
            }
        }

        stage('Matrix Testing') {

            when {
                expression {
                    params.RUN_TESTS == true
                }
            }

            matrix {
                axes {
                    axis {
                        name 'TEST_SUITE'
                        values 'inventory', 'validation'
                    }
                }

                stages {

                    stage('Execute Pytest') {
                        steps {
                            bat '''
                            if not exist reports mkdir reports

                            "%PYTHON%" -m pytest -v tests/test_%TEST_SUITE%.py --junitxml=reports/%TEST_SUITE%-results.xml
                            '''
                        }

                        post {
                            always {
                                junit(
                                    testResults: 'reports/*-results.xml',
                                    allowEmptyResults: true
                                )

                                archiveArtifacts(
                                    artifacts: 'reports/*-results.xml',
                                    allowEmptyArchive: true
                                )
                            }
                        }
                    }
                }
            }
        }
    }

    post {

        success {
            echo '======================================'
            echo 'INVENTORY CI PIPELINE SUCCESSFUL'
            echo '======================================'
        }

        failure {
            echo 'INVENTORY CI PIPELINE FAILED'
        }

        always {
            echo 'Jenkins Pipeline Execution Completed'
        }
    }
}
