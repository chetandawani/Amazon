from django.urls import path, include
from authen import views

urlpatterns = [

    path("signUp/", views.signup, name="signup"),
    path("logIn/", views.loginhandle, name="li"),
    path("logOut/", views.handlelogout, name="lt"),
    path("activate/<uidb64>/<token>", views.ActivateAccountView.as_view(), name="activate"),
]
