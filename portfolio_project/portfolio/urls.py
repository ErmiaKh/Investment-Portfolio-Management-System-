# portfolio/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.portfolio_dashboard, name='portfolio_dashboard'),
    path('add/', views.add_asset, name='add_asset'),
    path('transaction/', views.record_transaction, name='record_transaction'),
]