from django.shortcuts import render
from .models import StockData
from .forms import StockDataForm  # Import the form you created
import pandas as pd
import numpy as np
import math
from sklearn.metrics import mean_squared_error, mean_absolute_error, explained_variance_score, r2_score 
from sklearn.metrics import mean_poisson_deviance, mean_gamma_deviance
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, LSTM
def home(request):
    return render(request, 'prediction/home.html')  # Create this template if it doesn't exist
def predict_stock(request):
    if request.method == 'POST':
        form = StockDataForm(request.POST)
        if form.is_valid():
            # Get user input from the form
            user_input_data = form.cleaned_data

            # Create a DataFrame with the user input
            user_input_df = pd.DataFrame([user_input_data])

            # Use the predict_next_days method to get predictions for the user input
            user_input_predictions = StockData.predict_next_days(user_input_df)

            # Pass the data to the template
            context = {
                'user_input_data': user_input_data,
                'user_input_predictions': user_input_predictions,
            }

            return render(request, 'prediction/predict_stock.html', context)
    else:
        form = StockDataForm()

    return render(request, 'prediction/home.html', {'form': form})
