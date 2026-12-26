from django.urls import path
from . import views

urlpatterns = [
    # API documentation
    path('', views.getRoutes, name='api-routes'),
    
    # Room endpoints
    path('rooms/', views.getRooms, name='rooms-list'),
    path('rooms/<str:pk>/', views.getRoom, name='room-detail'),
    path('rooms/<str:pk>/update/', views.updateDeleteRoom, name='room-update-delete'),
    
    # Message endpoints
    path('messages/', views.getMessages, name='messages-list'),
    path('messages/<str:pk>/delete/', views.deleteMessage, name='message-delete'),
]