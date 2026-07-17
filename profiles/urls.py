"""URL routes for the profiles app."""

from django.urls import path

from . import views

# NOTE: public self-registration is deliberately NOT routed here. The steam/DST
# register flow belongs to the game-server side, not the public brand. Accounts on
# robotunderlord.com are created by Eric in Django admin (members / content editing).
urlpatterns = [
    path('', views.my_profile, name='profile'),
    path('auth-check/', views.auth_check, name='auth_check'),
]
