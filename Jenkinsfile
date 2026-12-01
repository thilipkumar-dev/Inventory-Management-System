
pipeline {
    agent any

<<<<<<< HEAD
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
=======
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

>>>>>>> 1c8ca45cdc99e4db9599f055a990dc3a0a871926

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
<<<<<<< HEAD

=======
        timestamps()
>>>>>>> 1c8ca45cdc99e4db9599f055a990dc3a0a871926
        skipDefaultCheckout(true)
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
<<<<<<< HEAD

                echo 'GitHub source code downloaded successfully'
            }
        
        stage('Validate Python') {
            steps {
                bat '''
                "%PYTHON%" --version
                '''
=======
                echo 'GitHub source code checkout completed'
            }
        }

        stage('Validate Python') {
            steps {
                bat '"%PYTHON%" --version'
>>>>>>> 1c8ca45cdc99e4db9599f055a990dc3a0a871926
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
<<<<<<< HEAD
                bat '''
                "%PYTHON%" -m pip install -r requirements.txt
                '''
=======
                bat '"%PYTHON%" -m pip install -r requirements.txt'
>>>>>>> 1c8ca45cdc99e4db9599f055a990dc3a0a871926
            }
        }

        stage('Application Validation') {
            steps {
                bat '''
                "%PYTHON%" -c "from app import create_app; app=create_app(); response=app.test_client().get('/health'); assert response.status_code == 200; print('Application health check passed')"
                '''
<<<<<<< HEAD
            }
        }

        stage('Build Configuration') {
            steps {
                echo "Environment: ${params.APP_ENV}"
                echo "Version: ${params.VERSION}"
                echo "Run Tests: ${params.RUN_TESTS}"
                echo "Region: ${params.DEPLOY_REGION}"
=======
>>>>>>> 1c8ca45cdc99e4db9599f055a990dc3a0a871926
            }
        }

        stage('Matrix Testing') {
<<<<<<< HEAD

            when {
                expression {
                    params.RUN_TESTS == true
                }
            }

=======
            when {
    expression {
        params.RUN_TESTS == true
    }
}         
>>>>>>> 1c8ca45cdc99e4db9599f055a990dc3a0a871926
            matrix {
                axes {
                    axis {
                        name 'TEST_SUITE'
                        values 'inventory', 'validation'
                    }
                }

                stages {
<<<<<<< HEAD

                    stage('Execute Pytest') {
                        steps {
                            bat '''
                            if not exist reports mkdir reports

=======
                    stage('Run Automated Tests') {
                        steps {
                            bat '''
                            if not exist reports mkdir reports
>>>>>>> 1c8ca45cdc99e4db9599f055a990dc3a0a871926
                            "%PYTHON%" -m pytest -v tests/test_%TEST_SUITE%.py --junitxml=reports/%TEST_SUITE%-results.xml
                            '''
                        }

                        post {
                            always {
<<<<<<< HEAD
                                junit(
                                    testResults: 'reports/*-results.xml',
                                    allowEmptyResults: true
                                )

                                archiveArtifacts(
                                    artifacts: 'reports/*-results.xml',
                                    allowEmptyArchive: true
=======
                                junit testResults: 'reports/*-results.xml',
                                      allowEmptyResults: false

                                archiveArtifacts(
                                    artifacts: 'reports/*-results.xml',
                                    allowEmptyArchive: false
>>>>>>> 1c8ca45cdc99e4db9599f055a990dc3a0a871926
                                )
                            }
                        }
                    }
                }
            }
        }
    }

    post {
<<<<<<< HEAD

=======
>>>>>>> 1c8ca45cdc99e4db9599f055a990dc3a0a871926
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

        always {
            echo 'Jenkins pipeline execution completed.'
        }
    }
}
