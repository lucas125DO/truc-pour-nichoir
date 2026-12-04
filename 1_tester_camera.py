import time
import requests
from picamera2 import Picamera2
from config import TAILLE_PHOTO

# Nom du fichier photo
PHOTO = "test.jpg"

# Adresse du serveur
adresse = "http://10.10.23.69:8000/photos"

# Initialisation de la caméra
camera = Picamera2()

# Configuration de la caméra
camera.configure(camera.create_still_configuration(
    main={"size": TAILLE_PHOTO}
))

# Démarrage de la caméra
camera.start()

# Attendre 2 secondes pour régler la luminosité
time.sleep(2)

# Prendre et enregistrer la photo
camera.capture_file(PHOTO)

# Arrêter la caméra
camera.stop()

print("Une photo a été enregistrée : test.jpg")

# Ouvrir la photo et l'envoyer au serveur
with open(PHOTO, "rb") as fichier:

    # Informations sur le nichoir
    donnees = {"nichoir_id": 2}

    # Préparer le fichier à envoyer
    fichiers = {
        "photo": ("test.jpg", fichier, "image/jpeg")
    }

    # Envoyer la photo au serveur
    reponse = requests.post(
        adresse,
        data=donnees,
        files=fichiers,
        timeout=90
    )

# Afficher le résultat de l'envoi
print("Code reçu :", reponse.status_code)

if reponse.status_code == 200:
    print("La photo a été envoyée avec succès !")
else:
    print("Erreur lors de l'envoi de la photo.")
