from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # Root URL handled here
    path('books/', views.get_books, name='get_books'),
    path('books/<int:pk>/', views.get_book_detail, name='api-book_detail'),
    path('auth/register/', views.api_register, name='api-register'),
    path('auth/login/', views.api_login, name='api-login'),
    path('auth/logout/', views.api_logout, name='api-logout'),

]
