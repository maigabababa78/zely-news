# Zely News — Plateforme d'Actualités Multi-Domaines, Web TV 24/7, Score en direct & ZeMercato

Application web complète développée avec **Django** combinant :
- **Actualités Multi-Domaines & Fil 24/7** : Synchronisation automatique de dépêches et articles depuis les flux RSS francophones.
- **Foot • Score en direct & ZeMercato** :
  - Synchronisation 100 % réelle via l'API publique **ESPN Soccer** (et connecteurs **Football-Data.org** / **API-Football** / **TheSportsDB**) sur 8 compétitions majeures (*Ligue 1, UEFA Champions League, Europa League, Conference League, Premier League, LaLiga, Serie A, Bundesliga*).
  - **Page dédiée par match** (`/sport/match/<id>/`) affichant le fil chronologique des événements (buteurs, passeurs, cartons), les statistiques comparatives, et les compositions d'équipes sur terrain tactique 2D.
  - **Classements officiels** et **Tableau des transferts ZeMercato** avec indice de fiabilité.
- **Studio Web TV 24/7 & Shorts** : Direct continu avec lecteur Picture-in-Picture (PiP), grille TV, replays VOD et questions interactives au plateau.
- **Le Pouls Citoyen** : Débats contradictoires argumentés, sondages en direct et signalements citoyens géolocalisés.
- **Espace Utilisateur Connecté** (`/mon-espace/`) : Menu déroulant rapide et pages dédiées (*Mon Flux, Mon Club & Matchs, Mes Favoris, Mes Contributions, Paramètres*).

## Installation & Lancement rapide

```powershell
# 1. Créer et activer l'environnement virtuel
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Installer les dépendances
pip install -r requirements.txt

# 3. Appliquer les migrations
python manage.py migrate

# 4. Lancer le serveur de développement
python manage.py runserver 8000
```

Accédez ensuite à `http://127.0.0.1:8000/`.


## Configuration pour la mise en ligne

Le lancement local se fait avec `python manage.py runserver`. Les points d’entrée WSGI et ASGI utilisent les réglages de production par défaut.

Avant le premier déploiement, renseignez dans l’environnement de l’hébergement :

- `ZELY_SECRET_KEY` avec une clé Django aléatoire conservée dans les secrets de l’hébergement.
- `ZELY_ALLOWED_HOSTS` avec vos noms de domaine séparés par des virgules.
- `ZELY_DB_PATH` avec le chemin absolu de la base de production, situé sur un volume persistant. Créez une base dédiée et vérifiez le contenu à publier.

Appliquez les migrations et préparez les fichiers statiques avant le démarrage du serveur de production :

```text
python manage.py migrate --settings=zelynews.production
python manage.py collectstatic --noinput --settings=zelynews.production
python manage.py createsuperuser --settings=zelynews.production
python manage.py check --deploy --settings=zelynews.production
```

Configurez HTTPS et la diffusion de `staticfiles/` chez l’hébergeur. Si HTTPS est terminé par un proxy, faites vérifier la transmission du protocole d’origine dans cette configuration. Vérifiez ensuite la connexion, les notifications et la lecture des médias depuis le domaine public.
