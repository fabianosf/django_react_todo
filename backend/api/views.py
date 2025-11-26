from rest_framework import viewsets
from .models import Tarefa
from .serializers import TarefaSerilializer
from rest_framework.permissions import AllowAny


class TarefaViewSet(viewsets.ModelViewSet):
    queryset = Tarefa.objects.all()
    serializer_class = TarefaSerilializer
    permission_classes = [AllowAny]