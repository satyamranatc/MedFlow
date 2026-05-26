from  rest_framework.serializers import ModelSerializer

from .models import Patents

class PatentsSerializer(ModelSerializer):
    class Meta:
        model = Patents
        fields = '__all__'