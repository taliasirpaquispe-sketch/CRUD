from django.test import TestCase
from .models import Item

class ItemTest(TestCase):
    def test_create_item(self):
        obj = Item.objects.create(title="Test", description="Desc")
        self.assertEqual(Item.objects.count(), 1)
        self.assertEqual(obj.title, "Test")
