from rest_framework import viewsets
from .models import MiniProject
from .serializers import MiniProjectSerializer

class MiniProjectViewSet(viewsets.ModelViewSet):
    queryset = MiniProject.objects.all()
    serializer_class = MiniProjectSerializer

    def get_queryset(self):
        queryset = self.queryset
        # Optional: filter by query params
        status = self.request.query_params.get('status')
        priority = self.request.query_params.get('priority')
        assigned = self.request.query_params.get('assigned_trainee')

        if status:
            queryset = queryset.filter(status=status)
        if priority:
            queryset = queryset.filter(priority=priority)
        if assigned:
            queryset = queryset.filter(assigned_trainee=assigned)

        return queryset
