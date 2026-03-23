from django.urls import path
from . import views

urlpatterns = [
    path('', views.fare_prediction_view, name='fare_prediction'),
]