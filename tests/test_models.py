from django.test import TestCase
from restaurant.models import Menu


class MenuItemTest(TestCase):
    def test_get_item(self):
        item = Menu.objects.create(
            name='IceCream',
            description='Vanilla scoop',
            price=80.00,
            category='Dessert',
            available=True,
        )
        self.assertEqual(str(item), 'IceCream')