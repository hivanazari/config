from django.db import models
from django.contrib.auth.base_user import BaseUserManager
# Create your models here.
class UserManger(BaseUserManager):
    def create_user(self,phone,password=None, **extra_fields):
       if not phone:
           raise ValueError("Phone Number is reuired")
       extra_fields.setdefault('is_staff',False)
       extra_fields.setdefault('is_superuser',False)
       user=self.model(phone=phone,**extra_fields)
       user.set_unusable_password()
       user.save(using=self._db)
       return user
    def create_superuser(self,username,email=None,password=None, **extra_fields):
        extra_fields.setdefault('is_staff',True)
        extra_fields.setdefault('is_superuser',True)
        extra_fields.setdefault('is_active',True)
        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')
        if not username:
            raise ValueError("Username is required")
        if not email:
            raise ValueError("Email is required")
        if not password:
            raise ValueError("Password is required")
        user=self.model(username=username,email=self.normalize_email(email) ,**extra_fields)
        user.set_password(password) 
        user.save(using=self._db)
        return user

