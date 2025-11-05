# from django.contrib.auth.models import User
# from django.db import models


# class Profile(models.Model):
#     user = models.OneToOneField(
#         User, on_delete=models.CASCADE, related_name='profile'
#     )
#     business_name = models.CharField(max_length=255, blank=True, null=True)
#     avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)

#     def __str__(self):
#         return self.user.username
