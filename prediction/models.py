import os
from django.db import models
import pandas as pd
import numpy as np
import math
from sklearn.metrics import mean_squared_error, mean_absolute_error, explained_variance_score, r2_score 
from sklearn.metrics import mean_poisson_deviance, mean_gamma_deviance
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, LSTM

import joblib

# Chemin relatif au fichier courant : fonctionne quel que soit l'OS ou la machine
MODEL_PATH = os.path.join(os.path.dirname(__file__), 'lstm_model_apple.joblib')

class StockData(models.Model):
    date = models.DateTimeField()
    open_price = models.FloatField()
    high_price = models.FloatField()
    low_price = models.FloatField()
    close_price = models.FloatField()
    adj_close_price = models.FloatField()
    volume = models.IntegerField()
    aggregated_sentiment = models.IntegerField()

    @classmethod
    def preprocess_data(cls, data):
        # Assuming 'data' is a DataFrame with the same columns as in the model
        # Convert date field from string to Date format and make it index
        data['date'] = pd.to_datetime(data['date'])
        data.sort_values(by='date', inplace=True)

        # Normalize / scale close value between 0 to 1
        scaler = MinMaxScaler(feature_range=(0, 1))
        close_prices = data[['close_price']]
        close_prices_scaled = scaler.fit_transform(np.array(close_prices).reshape(-1, 1))
        data['close_price'] = close_prices_scaled

        return data

    @classmethod
    def predict_next_days(cls, data, time_step=15):
        # Charge le modèle avec un chemin relatif (portable sur toute machine/OS)
        model = joblib.load(MODEL_PATH)

        # NOTE / LIMITATION CONNUE :
        # Le MinMaxScaler ci-dessous est re-fitté sur les données passées en entrée
        # (souvent une seule ligne via le formulaire), au lieu de réutiliser le scaler
        # entraîné à l'origine sur tout l'historique. Le résultat inverse_transform
        # n'est donc qu'une approximation. Pour un résultat fiable, sauvegarder le
        # scaler d'entraînement (ex. 'scaler_apple.joblib') à côté du modèle et le
        # recharger ici au lieu d'en recréer un nouveau.
        preprocessed_data = cls.preprocess_data(data)

        # Extract the close prices for the last 'time_step' days
        last_days_close_prices = preprocessed_data['close_price'].values[-time_step:].reshape((1, time_step, 1))

        # Predict the next day
        prediction = model.predict(last_days_close_prices, verbose=0)

        # Inverse transform to get the original scale
        scaler = MinMaxScaler(feature_range=(0, 1))  # TODO: remplacer par le scaler d'entraînement persisté
        prediction = scaler.inverse_transform(prediction.reshape(-1, 1))[0][0]

        return prediction
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
#         # Use the same preprocessing on the new data
#         preprocessed_data = cls.preprocess_data(data)

#         # Extract the close prices for the last 'time_step' days
#         last_days_close_prices = preprocessed_data['close_price'].values[-time_step:].reshape((1, time_step, 1))

#         # Predict the next 'pred_days' days
#         predicted_values = []
#         for i in range(pred_days):
#             prediction = model.predict(last_days_close_prices, verbose=0)
#             last_days_close_prices = np.roll(last_days_close_prices, -1, axis=1)
#             last_days_close_prices[0, -1, 0] = prediction[0, 0]
#             predicted_values.append(prediction[0, 0])

#         # Inverse transform to get the original scale
#         predicted_values = scaler.inverse_transform(np.array(predicted_values).reshape(-1, 1)).reshape(1, -1).tolist()[0]

#         return predicted_values
