from django.test import TestCase
from django.urls import reverse
from apps.portfolio.models import Project

class PortfolioTests(TestCase):
    def test_portfolio_list_view_auto_seeds(self):
        # Accessing portfolio list should trigger auto-seeding if database is empty
        response = self.client.get(reverse('portfolio'))
        self.assertEqual(response.status_code, 200)
        
        # Verify projects were seeded
        self.assertTrue(Project.objects.exists())
        self.assertContains(response, "Reliance Jio Digital")
        self.assertContains(response, "Global Commerce Platform")

    def test_portfolio_detail_view(self):
        # First trigger seeding
        self.client.get(reverse('portfolio'))
        
        # Get Reliance project
        project = Project.objects.get(slug='reliance-jio-digital')
        
        # Access detail page
        response = self.client.get(reverse('portfolio_detail', args=[project.slug]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, project.title)
        self.assertContains(response, "The Challenge")
        self.assertContains(response, "The Solution")
        self.assertContains(response, "Key Results")
