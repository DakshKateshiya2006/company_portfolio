from django.urls import path
from .views import HomeView, AboutView, ServicesView, ContactView, PrivacyView, TermsView

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('about/', AboutView.as_view(), name='about'),
    path('services/', ServicesView.as_view(), name='services'),
    path('contact/', ContactView.as_view(), name='contact'),
    path('privacy-policy/', PrivacyView.as_view(), name='privacy_policy'),
    path('terms-conditions/', TermsView.as_view(), name='terms_conditions'),
]
