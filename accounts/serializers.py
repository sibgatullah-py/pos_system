# # accounts/serializers.py
# from dj_rest_auth.registration.serializers import RegisterSerializer
# from rest_framework import serializers


# class CustomRegisterSerializer(RegisterSerializer):
#     first_name = serializers.CharField(required=False)
#     last_name = serializers.CharField(required=False)

#     def get_cleaned_data(self):
#         data = super().get_cleaned_data()
#         data['first_name'] = self.validated_data.get('first_name', '')
#         data['last_name'] = self.validated_data.get('last_name', '')
#         return data
