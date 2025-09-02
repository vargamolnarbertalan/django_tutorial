from django.test import TestCase
from django.urls import reverse


class ExampleTests(TestCase):
    def test_example(self):
        response = self.client.get(reverse("example", args=("John",)))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content, b"Hello, John!")
