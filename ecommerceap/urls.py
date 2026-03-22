from django.urls import path, include
from ecommerceap import views 

urlpatterns = [
    path('',views.index, name='index'),
    path('about',views.about, name='about'),
    path('contact',views.contact, name='contact'),
    path('registration',views.registration, name='registration'),
    path('card',views.card, name='card'),
    path('Check-Out',views.checkout, name='ctscan'),
    path("payment/", views.Payment, name="payment"),
    # path("logIn/", views.login, name="login"),
    # path("logOut/", views.logout, name="logout")

]
