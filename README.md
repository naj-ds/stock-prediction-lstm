# 📈 Apple Stock Price Prediction — LSTM + Django

Application web permettant de prédire le prochain cours de clôture de l'action **Apple (AAPL)** à partir de son historique récent, grâce à un modèle **LSTM (Long Short-Term Memory)** entraîné avec Keras/TensorFlow et exposé via une interface **Django**.

## 🎯 Objectif du projet

Plutôt que de garder le modèle de prédiction dans un notebook, ce projet l'intègre dans une véritable application web : l'utilisateur saisit les données de marché récentes (prix d'ouverture, plus haut, plus bas, clôture, volume, etc.) via un formulaire, et l'application renvoie une prédiction du prochain cours de clôture.

## 🛠️ Stack technique

| Composant | Rôle |
|---|---|
| **Django** | Backend web (routes, formulaire, templates) |
| **TensorFlow / Keras** | Architecture et exécution du modèle LSTM |
| **scikit-learn** | Normalisation des données (`MinMaxScaler`), métriques d'évaluation |
| **pandas / numpy** | Manipulation des séries temporelles |
| **joblib** | Sérialisation/chargement du modèle entraîné |

## 🧠 Fonctionnement

```
Formulaire utilisateur (date, OHLC, volume, sentiment)
        │
        ▼
StockDataForm (validation des champs)
        │
        ▼
StockData.preprocess_data()  →  tri par date + normalisation (MinMaxScaler)
        │
        ▼
StockData.predict_next_days()  →  charge lstm_model_apple.joblib
        │                          reshape en séquence (1, 15, 1)
        ▼
Modèle LSTM  →  prédiction (échelle normalisée)
        │
        ▼
Dénormalisation  →  prédiction affichée à l'utilisateur
```

Le modèle LSTM prend en entrée une **séquence des 15 derniers cours de clôture normalisés** et prédit le cours du jour suivant.

## 📁 Structure du projet

```
stock_prediction_project/
├── manage.py
├── requirements.txt
├── stock_prediction_project/       # Configuration Django (settings, urls, wsgi)
└── prediction/                     # Application principale
    ├── models.py                   # Prétraitement + chargement/inférence du LSTM
    ├── views.py                    # Vues home / predict_stock
    ├── forms.py                    # Formulaire de saisie des données de marché
    ├── lstm_model_apple.joblib     # Modèle LSTM pré-entraîné
    └── templates/prediction/       # home.html, predict_stock.html
```

## 🚀 Installation et lancement

```bash
# 1. Cloner le repo
git clone https://github.com/<ton-user>/stock-prediction-lstm.git
cd stock-prediction-lstm

# 2. Créer un environnement virtuel
python -m venv venv
source venv/bin/activate      # Windows : venv\Scripts\activate

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Appliquer les migrations Django
python manage.py migrate

# 5. Lancer le serveur
python manage.py runserver
```

Rends-toi ensuite sur `http://127.0.0.1:8000/` pour utiliser l'application.

## 📊 Utilisation

1. Ouvre la page d'accueil.
2. Renseigne les champs du formulaire : date, prix d'ouverture, plus haut, plus bas, clôture, clôture ajustée, volume, sentiment agrégé.
3. Clique sur **Predict Stock**.
4. La prédiction du prochain cours de clôture s'affiche.

## ⚠️ Limitations connues

- **Scaler non persisté** : la normalisation/dénormalisation utilise un `MinMaxScaler` recréé à chaque prédiction plutôt que le scaler original utilisé à l'entraînement. La prédiction affichée est donc une approximation. Correction recommandée : sauvegarder le scaler d'entraînement (`scaler_apple.joblib`) et le recharger dans `predict_next_days()`.
- **Une seule ligne en entrée** : le formulaire ne permet de saisir qu'une seule observation, alors que le modèle attend une séquence de 15 jours. En conditions réelles, il faudrait alimenter le modèle avec un historique complet (ex. via une API de données boursières) plutôt qu'une saisie manuelle.
- **`aggregated_sentiment`** : ce champ est présent dans le formulaire mais son mode de calcul (analyse de sentiment sur quelles sources ? quelle échelle ?) n'est pas documenté dans le code actuel.
- **Pas de jeu de test / métriques publiées** : le repo ne contient pas encore d'évaluation chiffrée (RMSE, MAE, R²) du modèle sur un jeu de test — à ajouter pour crédibiliser les résultats.
- **`DEBUG = True`** dans `settings.py` : à désactiver et à sortir la `SECRET_KEY` dans une variable d'environnement avant tout déploiement.

## 🔮 Améliorations possibles

- Brancher une API boursière (Yahoo Finance, Alpha Vantage) pour récupérer automatiquement les 15 derniers jours au lieu d'une saisie manuelle.
- Ajouter un graphique (Chart.js / Plotly) comparant valeurs réelles vs. prédites.
- Publier le notebook d'entraînement du LSTM (données, features, hyperparamètres, courbes de loss) pour la transparence.
- Ajouter des tests unitaires sur `preprocess_data` et `predict_next_days`.

## 📄 Licence

Ce projet est distribué sous licence MIT — voir le fichier [LICENSE](LICENSE).
