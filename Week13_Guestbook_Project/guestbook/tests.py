from django.test import Client, TestCase
from django.urls import reverse

from .forms import EntryForm
from .models import Entry


class GuestbookTests(TestCase):
    def test_get_renders_unbound_form_with_csrf_token(self):
        response = self.client.get(reverse('guestbook'))
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.context['form'].is_bound)
        self.assertContains(response, 'csrfmiddlewaretoken')

    def test_valid_submission_is_saved_and_redirects(self):
        response = self.client.post(reverse('guestbook'),
                                    {'name': 'Maria', 'message': 'Hello from NTC!'})
        self.assertRedirects(response, reverse('guestbook'))
        self.assertEqual(Entry.objects.count(), 1)
        self.assertEqual(Entry.objects.first().name, 'Maria')

    def test_blank_field_rerenders_with_errors_and_does_not_save(self):
        response = self.client.post(reverse('guestbook'),
                                    {'name': '', 'message': 'No name here'})
        self.assertEqual(response.status_code, 200)
        self.assertIn('name', response.context['form'].errors)
        self.assertContains(response, 'This field is required.')
        self.assertEqual(Entry.objects.count(), 0)

    def test_both_fields_blank_shows_two_errors(self):
        response = self.client.post(reverse('guestbook'), {'name': '', 'message': ''})
        self.assertEqual(len(response.context['form'].errors), 2)
        self.assertEqual(Entry.objects.count(), 0)

    def test_post_without_csrf_token_is_rejected_with_403(self):
        strict = Client(enforce_csrf_checks=True)
        response = strict.post(reverse('guestbook'),
                               {'name': 'Hacker', 'message': 'No token'})
        self.assertEqual(response.status_code, 403)
        self.assertEqual(Entry.objects.count(), 0)

    def test_form_is_valid_unit(self):
        self.assertTrue(EntryForm({'name': 'A', 'message': 'B'}).is_valid())
        self.assertFalse(EntryForm({'name': 'A', 'message': ''}).is_valid())
        self.assertFalse(EntryForm({'name': 'x' * 101, 'message': 'B'}).is_valid())
