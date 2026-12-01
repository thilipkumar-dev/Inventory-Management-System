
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
        description: 'Application build version'
    )

    booleanParam(
        name: 'RUN_TESTS',
        defaultValue: true,
        description: 'Enable or disable automated testing'
    )
}


    environment {
        PYTHON = 'C:/Users/Thilipkumar/AppData/Local/Python/pythoncore-3.15-64/python.exe'
    }

    options {
        buildDiscarder(
            logRotator(
                numToKeepStr: '20',
                artifactNumToKeepStr: '10'
            )
        )
        timestamps()
        skipDefaultCheckout(true)
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
                echo 'GitHub source code checkout completed'
            }
        }

        stage('Validate Python') {
            steps {
                bat '"%PYTHON%" --version'
            }
        }

        stage('Install Dependencies') {

stage('Build Configuration') {
    steps {
        echo "Application Environment: ${params.APP_ENV}"
        echo "Application Version: ${params.VERSION}"
        echo "Run Tests: ${params.RUN_TESTS}"
    }
}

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
                    stage('Run Automated Tests') {
                        steps {
                            bat '''
                            if not exist reports mkdir reports
                            "%PYTHON%" -m pytest -v tests/test_%TEST_SUITE%.py --junitxml=reports/%TEST_SUITE%-results.xml
                            '''
                        }

                        post {
                            always {
                                junit testResults: 'reports/*-results.xml',
                                      allowEmptyResults: false

                                archiveArtifacts(
                                    artifacts: 'reports/*-results.xml',
                                    allowEmptyArchive: false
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
            echo 'Inventory Management CI Pipeline Successful!'
        }

        failure {
            echo 'Inventory Management CI Pipeline Failed!'
        }

        always {
            echo 'Jenkins pipeline execution completed.'
        }
    }
}
