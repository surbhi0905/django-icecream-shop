from django.test import TestCase
from django.urls import reverse
from home.models import Contact

class ContactFormTestCase(TestCase):
    def test_contact_form_submission(self):
        # Verify initial database count is 0
        self.assertEqual(Contact.objects.count(), 0)
        
        # Submit test POST request to the contact view
        response = self.client.post(reverse('contact'), {
            'name': 'Test User',
            'email': 'testuser@example.com',
            'phone': '1234567890',
            'desc': 'This is a test message to verify SQL database entry.'
        })
        
        # Check response status is OK (renders the contact template)
        self.assertEqual(response.status_code, 200)
        
        # Check that Contact record was created in the SQL database
        self.assertEqual(Contact.objects.count(), 1)
        
        # Verify stored details match the submission
        contact = Contact.objects.first()
        self.assertEqual(contact.name, 'Test User')
        self.assertEqual(contact.email, 'testuser@example.com')
        self.assertEqual(contact.phone, '1234567890')
        self.assertEqual(contact.desc, 'This is a test message to verify SQL database entry.')
