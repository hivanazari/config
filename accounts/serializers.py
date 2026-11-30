from rest_framework import serializers

from accounts.models import User
class RequstOTPSerializer(serializers.Serializer):
    phone=serializers.CharField(max_length=15)
class VerifyOTPSerializer(serializers.Serializer):
    phone=serializers.CharField(max_length=15)
    code=serializers.CharField(max_length=6)
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['id','username','email','phone','is_verified']
        read_only_fields=fields
    