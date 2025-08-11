from django.shortcuts import render

# Create your views here.

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.core.mail import send_mail
from django.conf import settings # To access settings like EMAIL_HOST_USER

class ContactFormView(APIView):
    def post(self, request, *args, **kwargs):
        # Django REST Framework automatically parses JSON data from the request body
        name = request.data.get('name')
        email = request.data.get('email')
        message = request.data.get('message')

        # Basic validation: Check if all required fields are present
        if not all([name, email, message]):
            return Response(
                {"message": "All fields (name, email, message) are required."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            subject = f"New Portfolio Contact from {name} ({email})" # Include sender's email in subject
            email_message = f"""
            Name: {name}
            Email: {email}
            Message:
            {message}
            """
            # Use Django's send_mail function
            send_mail(
                subject,
                email_message,
                settings.EMAIL_HOST_USER,  # From email, defined in settings.py
                [settings.RECIPIENT_EMAIL], # To email, defined in settings.py (your email)
                fail_silently=False, # Set to True in production to avoid crashing on email failure
            )
            return Response(
                {"message": "Message sent successfully!"},
                status=status.HTTP_200_OK
            )
        except Exception as e:
            # Log the error for debugging (you'll see this in your terminal)
            print(f"Error sending email: {e}")
            return Response(
                {"message": "Failed to send message. Please try again later."},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )