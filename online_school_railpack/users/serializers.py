from rest_framework import serializers
from django.contrib.auth import get_user_model
User=get_user_model()
class RegisterSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True,min_length=6)
    class Meta: model=User; fields=['id','username','email','password','role']
    def create(self, vd):
        pwd=vd.pop('password'); role=vd.pop('role', User.Roles.STUDENT)
        user=User(**vd, role=role, is_active=False); user.set_password(pwd); user.save(); return user
