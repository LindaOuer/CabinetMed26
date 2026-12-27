# Gestion Cabinet Médical

[English](#english) | [Français](#français)

---

## English

A Django application for managing a medical practice: doctors, patients and appointments.

### Requirements

- [Git](https://git-scm.com/downloads)
- [uv](https://docs.astral.sh/uv/getting-started/installation/), which installs Python 3.13 and Django for you

### Installation

1. Get the project:

   ```bash
   git clone https://github.com/LindaOuer/CabinetMed26.git
   cd CabinetMed26
   ```

   If you received a zip file, extract it and open a terminal in the folder that contains `manage.py`.

2. Install the dependencies. This creates the `.venv` folder:

   ```bash
   uv sync
   ```

3. Start the server:

   ```bash
   uv run python manage.py runserver
   ```

4. Open the application:
   - Site: <http://127.0.0.1:8000/>
   - Admin: <http://127.0.0.1:8000/admin/>

Press `Ctrl+C` in the terminal to stop the server.

### Test accounts

The database `cabinet_medical.sqlite3` is included and contains test data only.

| Role | Username | Password |
|---|---|---|
| Super admin | `admin` | `admin` |
| Doctors | `poppy.pomfrey`, `severus.snape`, `maomao`, `luomen` | `Cabinet#2026` |
| Patients | `harry.potter`, `hermione.granger`, `ron.weasley`, `jinshi`, `gyokuyou`, `gaoshun` | `Cabinet#2026` |

Only `admin` can log in to the admin site. The doctor and patient accounts are for the login page that you will add to the application.

### Get the latest version

```bash
git pull
uv sync
uv run python manage.py migrate
```

---

## Français

Une application Django de gestion d'un cabinet médical : médecins, patients et rendez-vous.

### Prérequis

- [Git](https://git-scm.com/downloads)
- [uv](https://docs.astral.sh/uv/getting-started/installation/), qui installe Python 3.13 et Django pour vous

### Installation

1. Récupérez le projet:

   ```bash
   git clone https://github.com/LindaOuer/CabinetMed26.git
   cd CabinetMed26
   ```

   Si vous avez reçu un fichier zip, décompressez-le et ouvrez un terminal dans le dossier qui contient `manage.py`.

2. Installez les dépendances. Cette commande crée le dossier `.venv` :

   ```bash
   uv sync
   ```

3. Lancez le serveur :

   ```bash
   uv run python manage.py runserver
   ```

4. Ouvrez l'application :
   - Site : <http://127.0.0.1:8000/>
   - Administration : <http://127.0.0.1:8000/admin/>

Appuyez sur `Ctrl+C` dans le terminal pour arrêter le serveur.

### Comptes de test

La base de données `cabinet_medical.sqlite3` est fournie et ne contient que des données de test.

| Rôle | Nom d'utilisateur | Mot de passe |
|---|---|---|
| Super administrateur | `admin` | `admin` |
| Médecins | `poppy.pomfrey`, `severus.snape`, `maomao`, `luomen` | `Cabinet#2026` |
| Patients | `harry.potter`, `hermione.granger`, `ron.weasley`, `jinshi`, `gyokuyou`, `gaoshun` | `Cabinet#2026` |

Seul `admin` peut se connecter au site d'administration. Les comptes des médecins et des patients serviront pour la page de connexion que vous ajouterez à l'application.

### Récupérer la dernière version

```bash
git pull
uv sync
uv run python manage.py migrate
```
