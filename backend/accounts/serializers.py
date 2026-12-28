from django.contrib.auth import get_user_model
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    confirm_password = serializers.CharField(write_only=True)
    class Meta:
        model = User
        fiedls = (
            "id",
            "username",
            "full_name",
            "email",
            "password",
            "confirm_password",
        )

    def validated_data(self, attrs):
        password = attrs.get("password")
        confirm_password = attrs.get("confirm_password")

        if password != confirm_password:
            raise serializers.ValidationError({"confirm_password": "Las contraseñas no coinciden"})
        return attrs

    def create(self, validated_data):
        validated_data.pop("confirm_password", None)

        user = User.objects.create_user(**validated_data)

        return user

class LoginSerializer(TokenObtainPairSerializer):
    pass
