pipeline {
    agent any

    options {
        buildDiscarder(
            logRotator(
                numToKeepStr: '20',
                artifactNumToKeepStr: '10'
            )
        )
        timestamps()
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
                echo 'Source code downloaded from GitHub'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat 'python -m pip install -r requirements.txt'
            }
        }

        stage('Prepare Reports') {
            steps {
                bat 'if not exist reports mkdir reports'
            }
        }

        stage('Matrix Testing') {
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
                            bat "python -m pytest tests/test_${TEST_SUITE}.py -v --junitxml=reports/${TEST_SUITE}-results.xml"
                        }
                    }
                }
            }
        }

    }

    post {
        always {
            junit allowEmptyResults: true,
                  testResults: 'reports/*-results.xml'

            archiveArtifacts(
                artifacts: 'reports/*-results.xml',
                allowEmptyArchive: true
            )
        }

        success {
            echo 'Inventory Management CI Pipeline Successful!'
        }

        failure {
            echo 'Inventory Management CI Pipeline Failed!'
        }
    }
}
