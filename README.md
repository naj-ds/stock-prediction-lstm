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

## 📊 Utilisation

1. Ouvre la page d'accueil.
2. Renseigne les champs du formulaire : date, prix d'ouverture, plus haut, plus bas, clôture, clôture ajustée, volume, sentiment agrégé.
3. Clique sur **Predict Stock**.
4. La prédiction du prochain cours de clôture s'affiche.

## 📄 Licence

Ce projet est distribué sous licence MIT — voir le fichier [LICENSE](LICENSE).
