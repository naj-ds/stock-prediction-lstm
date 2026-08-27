from django.urls import path
from prediction import views


urlpatterns = [
    path('', views.home, name='home'),
    path('predict_stock/', views.predict_stock, name='predict_stock'),
    # Add more URLs as needed
]

