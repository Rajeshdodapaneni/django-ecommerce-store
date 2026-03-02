from django.urls import path
from .views.home import home
from .views.signup import Signup
from .views.login import LoginView
from django.contrib.auth.views import LogoutView
from .views.Loggedout import LoggedoutView


#views functions, class
urlpatterns = [
    path("",home.as_view(),name='home'),
    path('signup',Signup.as_view(),name='signup'),
    path('login/',LoginView.as_view(),name='login'),
    path('logged-out/',LoggedoutView.as_view(),name='loggedout'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
]
