from rest_framework import serializers
from .models import Student
import re
class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'
    def validate_name(self, value):
        if not re.match(r'^[A-Za-z ]+$', value):
            raise serializers.ValidationError(
                "Name should contain only English alphabets and spaces."
            )
        return value