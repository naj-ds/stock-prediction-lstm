from django.contrib import admin
from django.urls import path, include
from prediction import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('predict_stock/', views.predict_stock, name='predict_stock'),
    # Add more URLs as needed
]
