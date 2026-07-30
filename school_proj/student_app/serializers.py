from rest_framework import serializers # import serializers from DRF
from .models import Student # import Pokemon model from models.py

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student # specify what model this serializer is for
        fields = ["name", "student_email", "locker_number"]

class StudentAllSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student # specify what model this serializer is for
        # fields = "__all__" Cant have bot all and exclude. Exclude assumes all besides itself
        exclude = ["id"]