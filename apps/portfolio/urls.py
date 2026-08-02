from django.urls import path
from .views import ProjectListView, ProjectDetailView, ProjectCreateView, ProjectUpdateView, ProjectDeleteView

urlpatterns = [
    path('', ProjectListView.as_view(), name='portfolio'),
    path('project/create/', ProjectCreateView.as_view(), name='project_create'),
    path('<slug:slug>/', ProjectDetailView.as_view(), name='portfolio_detail'),
    path('<slug:slug>/update/', ProjectUpdateView.as_view(), name='project_update'),
    path('<slug:slug>/delete/', ProjectDeleteView.as_view(), name='project_delete'),
]
