from django.urls import path
from .views import (
    internship_list_web,
    internship_create_web,
    internship_update_status_web,
    InternshipRequestListCreateView,
    InternshipRequestDetailView,
)

urlpatterns = [
    # Lab 05 Web Routes
    path('internships/', internship_list_web, name='internship-list-web'),
    path('internships/new/', internship_create_web, name='internship-create-web'),
    path('internships/<int:pk>/status/<str:new_status>/', internship_update_status_web, name='internship-status-web'),
    # Lab 06 DRF API Routes
    path('api/v1/internships/', InternshipRequestListCreateView.as_view(), name='internship-list-create'),
    path('api/v1/internships/<int:pk>/', InternshipRequestDetailView.as_view(), name='internship-detail'),
]
