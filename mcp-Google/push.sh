# 1. Configurer l'authentification Docker pour Google
#gcloud auth configure-docker europe-west1-docker.pkg.dev

# 2. Créer l'image Docker localement 
docker build -t europe-west1-docker.pkg.dev/ynov-486018/mcp-ynov-final/mcp-ynov-final .

# 3. Créer le dépôt (si non existant)
#gcloud artifacts repositories create mcp-ynov-final --project=ynov-486018 --repository-format=docker --location=europe-west1

# 4. Pusher l'image sur Google Cloud
docker push europe-west1-docker.pkg.dev/ynov-486018/mcp-ynov-final/mcp-ynov-final