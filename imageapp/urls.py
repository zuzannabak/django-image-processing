from django.urls import path
from . import views

urlpatterns = [
    path('', views.upload_image, name='upload_image'),
    path('<int:pk>/', views.image_detail, name='image_detail'),
]
