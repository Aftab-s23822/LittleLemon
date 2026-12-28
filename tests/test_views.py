from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from restaurant.models import Menu
from restaurant.serializers import MenuSerializer

class MenuViewTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.item1 = Menu.objects.create(
            name='Pasta',
            description='Tomato basil pasta',
            price=12.50,
            category='Mains',
            available=True,
        )
        self.item2 = Menu.objects.create(
            name='Salad',
            description='Greek salad',
            price=8.00,
            category='Starters',
            available=True,
        )

    def test_getall(self):
        url = reverse('menu-items')
        response = self.client.get(url)
        expected = MenuSerializer(Menu.objects.all(), many=True).data
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, expected)