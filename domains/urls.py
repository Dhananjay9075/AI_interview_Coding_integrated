from django.urls import path
from .views import DomainListCreateView, DomainDetailView, DomainActiveListView

urlpatterns = [
    path('', DomainListCreateView.as_view(), name='domain-list-create'),
    path('active/', DomainActiveListView.as_view(), name='domain-active-list'),
    path('<int:pk>/', DomainDetailView.as_view(), name='domain-detail'),
]
