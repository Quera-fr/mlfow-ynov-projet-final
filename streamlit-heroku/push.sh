# Connexion au service container de Heroku
#heroku container:login 

# Création d'une application
#heroku create ynov-final-project --region eu

# Construction de l'image Docker 
Docker build -t registry.heroku.com/ynov-final-project/web . 

# Push de l'image Docker sur Heroku
docker push registry.heroku.com/ynov-final-project/web

# Configuration du conteneur pour l'application 
heroku stack:set container -a ynov-final-project

# Demarrage de l'application sur Heroku
heroku container:release web --app ynov-final-project

# Ouverture de l'application dans le navigateur 
#heroku open --app ynov-final-project

# Affichage des logs
#heroku logs --tail --app ynov-final-project