# Network Automation

Outil Python/Netmiko de sauvegarde et de vérification des configurations
d'un réseau d'entreprise simulé (GNS3, routeurs Cisco IOS).
Projet de soutenance, Licence 3 Systèmes et Réseaux.

> Version **0.1** : connexion pilotée par inventaire, sauvegarde horodatée
> des configurations, journalisation et bilan CSV.

## Fonctionnalités (v0.1)

- Lecture des équipements depuis un inventaire JSON (aucune IP dans le code)
- Connexion SSH avec Netmiko ; un équipement en échec n'arrête pas les autres
- Sauvegarde horodatée de la `running-config`, un dossier par exécution
- Journal d'exécution (écran + fichier)
- Bilan CSV : une ligne par équipement (OK ou cause de l'échec)

##Topologie du laboratoire

## Topologie du laboratoire

![Topologie du laboratoire GNS3](docs/topologie.jpg)

| Routeur | IP de gestion | Interfaces OSPF |
|---|---|---|
| R1 | 192.168.56.11 | e0/1 : 10.0.12.1 |
| R2 | 192.168.56.12 | e0/0 : 10.0.12.2, e0/2 : 10.0.23.1 |
| R3 | 192.168.56.13 | e0/0 : 10.0.23.2 |

## Prérequis

- Linux (testé sous Ubuntu 22.04) ou Windows avec Python 3.10.12
- Python 3.10.12 ou plus récent
- Un laboratoire GNS3 : routeurs R1, R2, R3 (Cisco IOS) joignables en SSH

## Installation

```bash
git clone git@github.com:BEKATECHNOLOGIE/network_automation.git
cd network_automation
python3 -m venv env
source env/bin/activate        # Windows : env\Scripts\activate
pip install -r requirements.txt
```

## Configuration

L'inventaire se trouve dans `configs/inventaire.json` :

```json
{
  "equipements": [
    {"nom": "R1", "ip": "192.168.56.11", "type": "cisco_ios",
     "role": "Routeur du laboratoire OSPF", "interfaces_ospf": {"e0/1": "10.0.12.1"}}
  ]
}
```

Les identifiants SSH ne sont **jamais** stockés dans le dépôt : ils sont
demandés au lancement.

## Utilisation

```bash
python scripts/main.py
```

Résultats produits (ignorés par Git) :

| Dossier | Contenu |
|---|---|
| `backups/AAAAMMJJ_HHMMSS/` | `R1.cfg`, `R2.cfg`, `R3.cfg` |
| `logs/` | journal horodaté de l'exécution |
| `rapports/` | `bilan_AAAAMMJJ_HHMMSS.csv` |

## Structure du projet

```
configs/       inventaire
scripts/       code (inventaire, connexion, sauvegarde, journalisation, bilan)
exercices/     exercices d'apprentissage
```

## Sécurité

- Aucun mot de passe ni clé privée dans le dépôt (`.gitignore`)
- Les sauvegardes et journaux restent locaux car ils contiennent des
  informations sensibles

## Limites connues

- L'IOS du laboratoire n'offre que des algorithmes SSH anciens (SHA1, CBC) ;
  le client a dû être adapté à paramiko==3.5.1.
  En production, on utiliserait une image récente avec des algorithmes modernes.
- Pas encore de déploiement de configuration, ni de retour arrière.

## Feuille de route

OSPF par modèle Jinja2, Ansible (rôles, Vault), validation automatique,
ACL, retour arrière, mesures comparatives.