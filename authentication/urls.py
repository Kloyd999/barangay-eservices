from django.urls import path
from authentication import views 

app_name = 'authentication'

urlpatterns = [
    path('', views.login_user, name='login_user'),
    path('register/', views.register, name='register'),
    path('register_staff/', views.register_staff, name='register_staff'),
    path('logout/', views.logout_user, name='logout_user'),
]