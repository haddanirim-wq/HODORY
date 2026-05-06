🏫HODORY—حضوري

Application de gestion des absences — Cycle Primaire Maroc

---

## ⚡ Installation rapide

```bash
# 1. Aller dans le dossier
cd HODORY

# 2. Installer toutes les bibliothèques
pip install -r requirements.txt

# 3. Lancer toute l'application
python main_hodory.py

# 4. Puis ouvrir
# http://127.0.0.1:8000
```

---

## 🗂️ Structure complète

HODORY/
│
├── requirements.txt✅ Toutes les bibliothèques
├── .env✅ Configuration
├── main_hodory.py ✅ Lancer toute l'application
├── Lancer_Hodory.bat ✅ Lancement en un clic
│
├── database/
│ ├── connection.py ✅ Connexion SQLite
│ └── schema.py ✅ 8 tables + index
│
├── models/
│ ├── etablissement.py✅
│ ├── abonnement.py ✅
│ ├── professeur.py ✅
│ ├── niveau.py ✅
│ ├── groupe.py ✅
│ ├── eleve.py✅
│ ├── absence.py✅ + AbsenceCumulative
│ └── historique.py ✅
│
├── repositories/
│ ├── repo_etablissement.py ✅ Auth directeur
│ ├── repo_abonnement.py✅ Essai + renouvellement
│ ├── repo_professeur.py✅ Auth professeur
│ ├── repo_niveau.py✅
│ ├── repo_groupe.py✅
│ ├── repo_eleve.py ✅ Import CSV
│ ├── repo_absence.py ✅ Logique cumulative
│ └── repo_historique.py✅
│
├── professeur/ ✅ CustomTkinter
│ ├── screens/
│ │ ├── login_screen.py ✅ Connexion
│ │ ├── accueil_screen.py ✅ Liste groupes
│ │ ├── saisie_screen.py✅ Saisie absences
│ │ └── historique_screen.py✅ Historique
│ └── widgets/
│ ├── sidebar.py✅ Navigation
│ └── sync_indicator.py ✅ Statut sync
│
├── directeur/✅ FastAPI + HTML
│ ├── app.py✅ Factory FastAPI
│ ├── routes/
│ │ ├── route_auth.py ✅ Login / Register
│ │ ├── route_dashboard.py✅ Tableau de bord
│ │ ├── route_niveaux.py✅ 6 niveaux
│ │ ├── route_groupes.py✅ Gestion groupes
│ │ ├── route_eleves.py ✅ Import CSV élèves
│ │ ├── route_absences.py ✅ Liste cumulative
│ │ ├── route_export.py ✅ Excel/PDF/CSV
│ │ └── route_abonnement.py ✅ Abonnement SaaS
│ └── templates/🔄 Étape 2 (HTML)
│
├── exports/
│ ├── export_excel.py ✅ .xlsx pour Massar
│ ├── export_pdf.py ✅ .pdf
│ └── export_csv.py ✅ .csv
│
└── shared/
├── constants/__init__.py ✅ Couleurs, constantes
└── utils/
├── session.py✅ Session utilisateur
└── sync_service.py ✅ Sync offline auto

## 🗄️ Base de données (8 tables)

| Table | Description ||---|---|
| `Etablissement` | Compte directeur |
| `Abonnement` | SaaS — essai 1 mois gratuit |
| `Professeur` | Comptes professeurs |
| `Niveau` | 1AEP → 6AEP (auto-créés) |
| `Groupe` | Niveau + Professeur |
| `Eleve` | Numéro + Nom |
| `Absence` | Matin/Après-midi + sync offline |
| `Historique_export` | Traçabilité exports |

Logique métier : matin + après-midi = 1 JOUR | seul = 1 DEMI-JOURNÉE

---

## 📚 Bibliothèques utilisées

| Bibliothèque | Rôle |

| `customtkinter` | Interface Professeur (desktop) |
| `fastapi + uvicorn` | Interface Directeur (web) |
| `jinja2` | Templates HTML directeur |
| `sqlite3` | Base de données (inclus Python) |
| `bcrypt` | Hash mots de passe |
| `openpyxl` | Export Excel pour Massar |
| `reportlab` | Export PDF |
| `requests` | Sync offline vers serveur |
| `schedule` | Tâches automatiques |
