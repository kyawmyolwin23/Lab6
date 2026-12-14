# internships/views.py
from django.contrib.auth import get_user_model
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from rest_framework import generics
from .models import InternshipRequest
from .forms import InternshipRequestForm
from .serializers import InternshipRequestSerializer


def _resolve_actor(user):
    if user and user.is_authenticated:
        return user
    User = get_user_model()
    return User.objects.first()


# --- Lab 05 Web Views ---
@login_required
def internship_list_web(request):
    items = InternshipRequest.objects.all().order_by('-created_at')
    return render(request, 'internships/list.html', {'internships': items})


@login_required
def internship_create_web(request):
    if request.method == 'POST':
        form = InternshipRequestForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.student = request.user
            obj.save()
            return redirect('internship-list-web')
    else:
        form = InternshipRequestForm()
    return render(request, 'internships/create.html', {'form': form})


@login_required
def internship_update_status_web(request, pk, new_status):
    item = get_object_or_404(InternshipRequest, pk=pk)
    if request.method == 'POST' and new_status in dict(InternshipRequest.STATUS_CHOICES):
        item.status = new_status
        item.save()
    return redirect('internship-list-web')


# --- Lab 06 DRF Generic Views ---
class InternshipRequestListCreateView(generics.ListCreateAPIView):
    serializer_class = InternshipRequestSerializer

    def get_queryset(self):
        queryset = InternshipRequest.objects.all().order_by('-created_at')
        status_param = self.request.query_params.get('status')
        if status_param:
            queryset = queryset.filter(status=status_param.strip().upper())
        return queryset

    def perform_create(self, serializer):
        actor = _resolve_actor(self.request.user)
        if actor is None:
            raise ValueError("No user exists in database. Create a superuser first with: python manage.py createsuperuser")
        serializer.save(student=actor)


class InternshipRequestDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = InternshipRequest.objects.all()
    serializer_class = InternshipRequestSerializer