from rest_framework import generics, filters, status
from rest_framework.response import Response
from jobs.models import Domain
from .serializers import DomainSerializer, DomainListSerializer
from .permissions import DomainAdminOnlyPermission
from utils.logger import ActionLogger


class DomainListCreateView(generics.ListCreateAPIView):
    queryset = Domain.objects.filter(is_active=True).order_by('name')
    permission_classes = [DomainAdminOnlyPermission]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'created_at']
    
    def get_serializer_class(self):
        return DomainSerializer if self.request.method == "POST" else DomainListSerializer
    
    def list(self, request, *args, **kwargs):
        ActionLogger.log_user_action(
            user=request.user,
            action='domain_list',
            details={'count': self.get_queryset().count()},
            status='SUCCESS'
        )
        return super().list(request, *args, **kwargs)
    
    def create(self, request, *args, **kwargs):
        ActionLogger.log_user_action(
            user=request.user,
            action='domain_create',
            details={'domain_name': request.data.get('name')},
            status='SUCCESS'
        )
        return super().create(request, *args, **kwargs)


class DomainDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Domain.objects.all()
    serializer_class = DomainSerializer
    permission_classes = [DomainAdminOnlyPermission]
    
    def retrieve(self, request, *args, **kwargs):
        ActionLogger.log_user_action(
            user=request.user,
            action='domain_retrieve',
            details={'domain_id': kwargs.get('pk')},
            status='SUCCESS'
        )
        return super().retrieve(request, *args, **kwargs)
    
    def update(self, request, *args, **kwargs):
        ActionLogger.log_user_action(
            user=request.user,
            action='domain_update',
            details={'domain_id': kwargs.get('pk')},
            status='SUCCESS'
        )
        return super().update(request, *args, **kwargs)
    
    def destroy(self, request, *args, **kwargs):
        domain = self.get_object()
        domain.is_active = False
        domain.save()
        
        ActionLogger.log_user_action(
            user=request.user,
            action='domain_delete',
            details={'domain_id': kwargs.get('pk'), 'domain_name': domain.name},
            status='SUCCESS'
        )
        
        return Response({'message': 'Domain deactivated successfully'}, status=status.HTTP_200_OK)


class DomainActiveListView(generics.ListAPIView):
    queryset = Domain.objects.filter(is_active=True).order_by('name')
    serializer_class = DomainListSerializer
    permission_classes = [DomainAdminOnlyPermission]
    
    def list(self, request, *args, **kwargs):
        ActionLogger.log_user_action(
            user=request.user,
            action='domain_active_list',
            details={'count': self.get_queryset().count()},
            status='SUCCESS'
        )
        return super().list(request, *args, **kwargs)

