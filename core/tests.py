from django.test import TestCase

from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model

User = get_user_model()


class TodoAPITest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="tester", password="testpass123"
        )
        url = reverse("token_obtain_pair")
        response = self.client.post(
            url, {"username": "tester", "password": "testpass123"}, format="json"
        )
        self.access_token = response.data["access"]
        self.auth_header = f"Bearer {self.access_token}"

    def test_unauthenticated_access(self):
        response = self.client.get("/api/todos/")
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_todo_authenticated(self):
        self.client.credentials(HTTP_AUTHORIZATION=self.auth_header)
        data = {"title": "Test todo", "completed": False}
        response = self.client.post("/api/todos/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["title"], "Test todo")