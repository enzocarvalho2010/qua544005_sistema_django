from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class NovoEventoViewTests(TestCase):
	def test_authenticated_user_can_open_new_event_form(self):
		user = get_user_model().objects.create_user(username="tester", password="test-pass")
		self.client.force_login(user)

		response = self.client.get(reverse("novo_evento"))

		self.assertEqual(response.status_code, 200)
		self.assertContains(response, "Cadastrar Novo Evento")
