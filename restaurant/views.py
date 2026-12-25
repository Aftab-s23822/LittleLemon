
from django.contrib.auth import authenticate
from django.shortcuts import render
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from knox.models import AuthToken

from .models import Booking


# Protected API
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def protected_view(request):
    return Response({
        'message': 'Welcome! You are authenticated.',
        'username': request.user.username
    })


# Login API
@api_view(['POST'])
def login_view(request):
    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(username=username, password=password)

    if user:
        token = AuthToken.objects.create(user)[1]
        return Response({
            'token': token,
            'username': user.username
        })

    return Response(
        {'error': 'Invalid username or password'},
        status=status.HTTP_401_UNAUTHORIZED
    )


# Authenticated user's booking list
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def booking_list(request):
    bookings = Booking.objects.select_related('customer').filter(
        customer=request.user
    )

    data = []

    for booking in bookings:
        data.append({
            'customer': booking.customer.username,
            'reservation_date': booking.reservation_date,
            'reservation_time': booking.reservation_time,
            'number_of_guests': booking.number_of_guests,
        })

    return Response(data)
def index(request):
    return render(request, 'index.html',{})