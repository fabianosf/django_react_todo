from rest_framework import serializers
from .models import Tarefa


class TarefaSerilializer(serializers.ModelSerializer):
    class Meta:
        model = Tarefa
        fields = ['id', 'titulo','descricao','concluida','data_criacao']
        
        