from rest_framework import serializers

from new_app.models import Student


class SnippetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'