from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.utils.text import slugify
from django.db.models import Q
from .models import Project

class ProjectListView(ListView):
    model = Project
    template_name = 'portfolio/list.html'
    context_object_name = 'projects'

    def get_queryset(self):
        # Auto-seed sample projects if database is empty
        if not Project.objects.exists():
            self.seed_default_projects()
        return Project.objects.all().order_by('-created_at')

    def seed_default_projects(self):
        projects_data = [
            {
                "title": "Reliance Jio Digital Platform Transformation",
                "slug": "reliance-jio-digital",
                "tagline": "Nationwide digital infrastructure and enterprise cloud integration for India's largest telecom and digital services network.",
                "description": "Architected high-scale enterprise cloud solutions, data pipeline optimization, and custom django-based integration portals to manage partner onboarding and real-time subscriber activation services.",
                "challenge": "Reliance Jio handles massive data flows for over 450 million active subscribers. The core operational bottlenecks were real-time subscriber activation tracking and partner integration delays across legacy vendor networks, resulting in latency and service delivery issues.",
                "solution": "Designed and deployed an event-driven django microservice stack integrated with Apache Kafka and Redis. Built secure, optimized partner integration portals to ingest regional reseller requests, and automated validation rules that filtered invalid data points automatically.",
                "results": "Slashed activation processing times by 40%, improved database read/write latencies by 60% using caching strategies, and eliminated manual verification efforts entirely for regional distributor onboardings.",
                "technologies": "Django Python PostgreSQL Redis Apache-Kafka Docker REST-APIs"
            },
            {
                "title": "Global Commerce Platform",
                "slug": "global-commerce",
                "tagline": "A scalable SaaS experience designed for rapid expansion across multiple regions.",
                "description": "Designed and deployed a secure, multi-tenant e-commerce core handling localized pricing, tax compliance, and payment gateways.",
                "challenge": "Scaling e-commerce operations across 12 countries with localized inventories and distinct regulatory requirements.",
                "solution": "Leveraged django-crispy-forms and secure tokenized authentication to construct a unified partner dashboard.",
                "results": "Supported 1.5M monthly transactions with zero downtime during peak holiday seasons.",
                "technologies": "Django PostgreSQL Stripe Tailwind-CSS AWS"
            },
            {
                "title": "FinTech Analytics Dashboard",
                "slug": "fintech-analytics",
                "tagline": "Real-time transactional insights and risk scoring for modern financial teams.",
                "description": "Developed an interactive dashboard showing transaction trends, fraud indicators, and machine learning-powered risk alerts.",
                "challenge": "Processing financial transactional logs in real-time with sub-second dashboard rendering times.",
                "solution": "Integrated Django channels with a Redis cache layer to stream transaction alerts to the client side instantly.",
                "results": "Detected fraud attempts 30% faster than legacy batch analysis pipelines.",
                "technologies": "Django Django-Channels Redis Chart.js"
            }
        ]
        
        for p_data in projects_data:
            Project.objects.create(**p_data)


class ProjectDetailView(DetailView):
    model = Project
    template_name = 'portfolio/detail.html'
    context_object_name = 'project'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'


class ProjectCreateView(LoginRequiredMixin, CreateView):
    model = Project
    fields = ['title', 'tagline', 'description', 'challenge', 'solution', 'results', 'technologies']
    template_name = 'portfolio/project_form.html'
    success_url = reverse_lazy('portfolio')

    def form_valid(self, form):
        form.instance.slug = slugify(form.instance.title)
        return super().form_valid(form)


class ProjectUpdateView(LoginRequiredMixin, UpdateView):
    model = Project
    fields = ['title', 'tagline', 'description', 'challenge', 'solution', 'results', 'technologies']
    template_name = 'portfolio/project_form.html'

    def get_success_url(self):
        return reverse_lazy('portfolio_detail', kwargs={'slug': self.object.slug})

    def form_valid(self, form):
        form.instance.slug = slugify(form.instance.title)
        return super().form_valid(form)


class ProjectDeleteView(LoginRequiredMixin, DeleteView):
    model = Project
    template_name = 'portfolio/project_confirm_delete.html'
    success_url = reverse_lazy('portfolio')
