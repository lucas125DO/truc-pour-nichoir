
#1 lorsque détécteur detecte => allumez la cam + prendre photo
import time
from picamera2 import Picamera2
from config import TAILLE_PHOTO

camera = Picamera2()
camera.configure(camera.create_still_configuration(main={"size": TAILLE_PHOTO}))
camera.start()

time.sleep(2)   # la caméra règle la lumière

camera.capture_file("test.jpg")
camera.stop()
print("Une photo a été enregistrée") : "test.jpg" 

import requests

# Adresse du serveur
adresse = "http://10.10.23.69:8000/photos"

# Ouvrir la photo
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

# Afficher le code de réponse du serveur
print("Code reçu :", reponse.status_code)
