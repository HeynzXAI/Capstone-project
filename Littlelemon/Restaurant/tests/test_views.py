from django.test import TestCase
from rest_framework.test import APIClient
from ..models import Menu
from ..serializers import MenuSerializer


class MenuViewTest(TestCase):
    def setUp(self):
        Menu.objects.create(Title="Pizza", Price=10, Inventory=50)
        Menu.objects.create(Title="Pasta", Price=8, Inventory=40)
        Menu.objects.create(Title="Salad", Price=6, Inventory=30)

    def test_getall(self):
        client = APIClient()
        response = client.get('/restaurant/menu/')
        items = Menu.objects.all()
        serializer = MenuSerializer(items, many=True)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data, serializer.data)
