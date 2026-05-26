pipeline {
    agent any
    environment {
        IMAGE_NAME = 'smart-coffee-sales-predictor'
        DOCKERHUB_REPO = 'yourdockerhub/smart-coffee-sales-predictor'
    }
    stages {
        stage('Clone GitHub Repository') { steps { git 'https://github.com/your-username/smart-coffee-sales-predictor.git' } }
        stage('Install Dependencies') { steps { sh 'pip install -r requirements.txt' } }
        stage('Run Training Script') { steps { sh 'python train_model.py' } }
        stage('Build Docker Image') { steps { sh 'docker build -t $IMAGE_NAME .' } }
        stage('Push Docker Image') { steps { sh 'docker tag $IMAGE_NAME $DOCKERHUB_REPO'; sh 'docker push $DOCKERHUB_REPO' } }
        stage('Deploy Container') { steps { sh 'docker rm -f coffee-sales-app || true'; sh 'docker run -d --name coffee-sales-app -p 5000:5000 $IMAGE_NAME' } }
    }
}
