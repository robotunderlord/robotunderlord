"""URL routes for the portfolio (public hub) app."""

from django.urls import path

from . import views

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
]
