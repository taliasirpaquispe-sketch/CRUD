from django.test import TestCase
from rest_framework.test import APIClient
from django.contrib.auth.models import User
from .models import Item

class APITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='test', password='pass')
        Item.objects.create(title='API Item', description='desc')
    def test_list_items(self):
        response = self.client.get('/api/items/')
        self.assertEqual(response.status_code, 200)
        self.assertTrue(isinstance(response.json(), list))
