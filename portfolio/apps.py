"""App config for the portfolio (public hub) application."""

from django.apps import AppConfig


class PortfolioConfig(AppConfig):
    """Django app config for the portfolio app."""

    default_auto_field = 'django.db.models.BigAutoField'
    name = 'portfolio'
