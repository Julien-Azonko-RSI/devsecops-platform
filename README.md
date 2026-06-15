# DevSecOps Platform

Ce projet est une plateforme web complète et sécurisée, entièrement construite avec Docker. Elle a été réalisée dans le cadre de mon apprentissage en cybersécurité (Master 2 Réseaux, Systèmes et Sécurité).

## C'est quoi ce projet ?

J'ai construit une petite application web (API en Python/Flask) et je l'ai entourée de tous les outils qu'on retrouve dans une vraie infrastructure DevSecOps : un reverse proxy sécurisé, une base de données, un système de cache, des outils de surveillance, et un scanner de vulnérabilités.

## Architecture

```
Internet
    │
    ▼
[Nginx - Reverse Proxy avec TLS] :443
    │
    ├──▶ [API Flask] :5000
    │         │
    │         ├──▶ [PostgreSQL] :5432
    │         └──▶ [Redis] :6379
    │
    ├──▶ [Grafana] :3000
    │         └──▶ [Prometheus] :9090
    │
    └──▶ [Wazuh] (supervision sécurité)

[Trivy] ──▶ scanne les images Docker pour trouver des failles
```

## Les outils utilisés

- **Flask** (Python) : pour créer l'API
- **Nginx** : reçoit toutes les requêtes et les redirige, avec un certificat TLS auto-signé pour chiffrer les échanges
- **PostgreSQL** : la base de données
- **Redis** : un système de cache rapide
- **Prometheus** : collecte des statistiques sur l'application (mémoire, CPU, requêtes...)
- **Grafana** : affiche ces statistiques sous forme de graphiques
- **Trivy** : scanne les images Docker pour trouver des vulnérabilités connues (CVE)
- **Wazuh** : surveille la sécurité de l'infrastructure (détection d'intrusions)
- **Docker / Docker Compose** : pour faire tourner tous ces services ensemble

## Ce que fait l'API

- `/health` : dit si l'application fonctionne
- `/cache` : teste si Redis fonctionne bien
- `/users` : récupère une liste d'utilisateurs depuis PostgreSQL
- `/metrics` : donne les statistiques pour Prometheus

## Comment installer le projet

### Ce qu'il faut avoir avant

- Docker
- Docker Compose
- OpenSSL

### Les étapes

1. Récupérer le projet :
```bash
git clone https://github.com/Julien-Azonko-RSI/devsecops-platform.git
cd devsecops-platform
```

2. Créer un fichier `.env` à la racine du projet avec tes propres mots de passe :
```env
POSTGRES_DB=devsecops_db
POSTGRES_USER=julien
POSTGRES_PASSWORD=ton_mot_de_passe
REDIS_PASSWORD=ton_mot_de_passe_redis
FLASK_SECRET_KEY=ta_cle_secrete
GRAFANA_ADMIN_PASSWORD=ton_mot_de_passe_grafana
```

3. Créer le certificat TLS (pour le HTTPS) :
```bash
openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
  -keyout nginx/certs/server.key \
  -out nginx/certs/server.crt \
  -subj "/C=TG/ST=Maritime/L=Lome/O=DevSecOps/CN=localhost"
```

4. Lancer tous les containers :
```bash
docker compose up -d --build
```

## Comment accéder aux services

| Service | Adresse | Identifiants |
|---------|---------|---------------|
| API (via Nginx, en HTTPS) | https://localhost | - |
| Prometheus | http://localhost:9090 | - |
| Grafana | http://localhost:3000 | admin / le mot de passe mis dans .env |

## Scanner les images avec Trivy

Pour lancer un scan de sécurité sur les images du projet :
```bash
bash trivy/scan.sh
```

Ça va vérifier chaque image et afficher les failles de sécurité (CVE) les plus graves (HIGH et CRITICAL).

## La partie sécurité

- Les mots de passe sont dans un fichier `.env` qui n'est jamais envoyé sur GitHub
- Toutes les communications passent en HTTPS grâce à Nginx
- Trivy permet de repérer les failles connues dans les images Docker utilisées
- Wazuh surveille l'infrastructure et peut détecter des comportements suspects

## À propos de moi

**Julien Azonko Fogan**
Étudiant en Master 2 Réseaux, Systèmes et Sécurité (RSI)
Orientation SOC / GRC / Audit

---

Sauvegarde ça :

```bash
nano README.md
```

Colle le contenu, sauvegarde avec `Ctrl + O` → `Entrée` → `Ctrl + X`, puis :

```bash
git add README.md
git commit -m "Ajout du README"
git push
```# DevSecOps Platform

Ce projet est une plateforme web complète et sécurisée, entièrement construite avec Docker. Elle a été réalisée dans le cadre de mon apprentissage en cybersécurité (Master 2 Réseaux, Systèmes et Sécurité).

## C'est quoi ce projet ?

J'ai construit une petite application web (API en Python/Flask) et je l'ai entourée de tous les outils qu'on retrouve dans une vraie infrastructure DevSecOps : un reverse proxy sécurisé, une base de données, un système de cache, des outils de surveillance, et un scanner de vulnérabilités.

## Architecture

```
Internet
    │
    ▼
[Nginx - Reverse Proxy avec TLS] :443
    │
    ├──▶ [API Flask] :5000
    │         │
    │         ├──▶ [PostgreSQL] :5432
    │         └──▶ [Redis] :6379
    │
    ├──▶ [Grafana] :3000
    │         └──▶ [Prometheus] :9090
    │
    └──▶ [Wazuh] (supervision sécurité)

[Trivy] ──▶ scanne les images Docker pour trouver des failles
```

## Les outils utilisés

- **Flask** (Python) : pour créer l'API
- **Nginx** : reçoit toutes les requêtes et les redirige, avec un certificat TLS auto-signé pour chiffrer les échanges
- **PostgreSQL** : la base de données
- **Redis** : un système de cache rapide
- **Prometheus** : collecte des statistiques sur l'application (mémoire, CPU, requêtes...)
- **Grafana** : affiche ces statistiques sous forme de graphiques
- **Trivy** : scanne les images Docker pour trouver des vulnérabilités connues (CVE)
- **Wazuh** : surveille la sécurité de l'infrastructure (détection d'intrusions)
- **Docker / Docker Compose** : pour faire tourner tous ces services ensemble

## Ce que fait l'API

- `/health` : dit si l'application fonctionne
- `/cache` : teste si Redis fonctionne bien
- `/users` : récupère une liste d'utilisateurs depuis PostgreSQL
- `/metrics` : donne les statistiques pour Prometheus

## Comment installer le projet

### Ce qu'il faut avoir avant

- Docker
- Docker Compose
- OpenSSL

### Les étapes

1. Récupérer le projet :
```bash
git clone https://github.com/Julien-Azonko-RSI/devsecops-platform.git
cd devsecops-platform
```

2. Créer un fichier `.env` à la racine du projet avec tes propres mots de passe :
```env
POSTGRES_DB=devsecops_db
POSTGRES_USER=julien
POSTGRES_PASSWORD=ton_mot_de_passe
REDIS_PASSWORD=ton_mot_de_passe_redis
FLASK_SECRET_KEY=ta_cle_secrete
GRAFANA_ADMIN_PASSWORD=ton_mot_de_passe_grafana
```

3. Créer le certificat TLS (pour le HTTPS) :
```bash
openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
  -keyout nginx/certs/server.key \
  -out nginx/certs/server.crt \
  -subj "/C=TG/ST=Maritime/L=Lome/O=DevSecOps/CN=localhost"
```

4. Lancer tous les containers :
```bash
docker compose up -d --build
```

## Comment accéder aux services

| Service | Adresse | Identifiants |
|---------|---------|---------------|
| API (via Nginx, en HTTPS) | https://localhost | - |
| Prometheus | http://localhost:9090 | - |
| Grafana | http://localhost:3000 | admin / le mot de passe mis dans .env |

## Scanner les images avec Trivy

Pour lancer un scan de sécurité sur les images du projet :
```bash
bash trivy/scan.sh
```

Ça va vérifier chaque image et afficher les failles de sécurité (CVE) les plus graves (HIGH et CRITICAL).

## La partie sécurité

- Les mots de passe sont dans un fichier `.env` qui n'est jamais envoyé sur GitHub
- Toutes les communications passent en HTTPS grâce à Nginx
- Trivy permet de repérer les failles connues dans les images Docker utilisées
- Wazuh surveille l'infrastructure et peut détecter des comportements suspects



