from django.test import TestCase


class HelloViewTest(TestCase):
    """Tests for the /api/hello/ endpoint."""

    def test_hello_with_name(self):
        """GET /api/hello/?name=Ali returns 200 with greeting."""
        response = self.client.get("/api/hello/?name=Ali")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data, {"message": "Hello, Ali!"})

    def test_hello_without_name(self):
        """GET /api/hello/ without name returns 400 with error."""
        response = self.client.get("/api/hello/")
        self.assertEqual(response.status_code, 400)
        data = response.json()
        self.assertEqual(data, {"error": "name query parameter is required"})

    def test_hello_with_blank_name(self):
        """GET /api/hello/?name=   returns 400 with error for blank name."""
        response = self.client.get("/api/hello/?name=%20%20%20")
        self.assertEqual(response.status_code, 400)
        data = response.json()
        self.assertEqual(data, {"error": "name query parameter is required"})

    def test_hello_with_whitespace_name(self):
        """GET /api/hello/?name= Ali returns greeting with stripped name."""
        response = self.client.get("/api/hello/?name= Ali")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data, {"message": "Hello, Ali!"})
