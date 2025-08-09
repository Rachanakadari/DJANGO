from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from .views import BookViewSet

router = DefaultRouter()
router.register(r'books', BookViewSet)

urlpatterns = [
    # Function-based API endpoints
    path('books/', views.get_books, name='get_books'),
    path('books/<int:pk>/', views.get_book_detail, name='api-book_detail'),
    path('auth/register/', views.api_register, name='api-register'),
    path('auth/login/', views.api_login, name='api-login'),
    path('auth/logout/', views.api_logout, name='api-logout'),

    # ViewSet-based endpoints from the router
    path('', include(router.urls)),
]
