from rest_framework import serializers
import re

class NameEmailValidation:
    def validate_client_name(self, value):
        if not isinstance(value, str):
            raise serializers.ValidationError('Client name must be a string')
        if not value.strip().replace(" ", "").isalpha():
            raise serializers.ValidationError('Client name should contain only letters')
        if len(value.strip()) < 3:
            raise serializers.ValidationError('Client name should contain at least 3 characters')
        return value
    def validate_client_email(self, value):
        if not isinstance(value, str):
            raise serializers.ValidationError('Client email must be a string')
        email_regex = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        if not re.match(email_regex, value):
            raise serializers.ValidationError('Invalid email format')
        return value