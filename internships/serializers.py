# internships/serializers.py
from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import InternshipRequest

User = get_user_model()


class StudentNestedSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'role']


class InternshipRequestSerializer(serializers.ModelSerializer):
    student = StudentNestedSerializer(read_only=True)
    student_username = serializers.ReadOnlyField(source='student.username')

    class Meta:
        model = InternshipRequest
        fields = [
            'id',
            'student',
            'student_username',
            'company_name',
            'position',
            'start_date',
            'end_date',
            'status',
            'created_at',
        ]
        read_only_fields = ['id', 'student', 'status', 'created_at']
    def validate(self, attrs):
            start_date = attrs.get('start_date')
            end_date = attrs.get('end_date')

            if self.instance is not None:
                if start_date is None:
                    start_date = self.instance.start_date
                if end_date is None:
                    end_date = self.instance.end_date

            if start_date and end_date and start_date >= end_date:
                raise serializers.ValidationError({
                    'end_date': 'end_date must be later than start_date.'
                })
            return attrs