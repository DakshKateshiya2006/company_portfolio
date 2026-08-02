from django.urls import path
from .views import career_list, career_detail

urlpatterns = [
    path('', career_list, name='careers'),
    path('<slug:slug>/', career_detail, name='career_detail'),
]
