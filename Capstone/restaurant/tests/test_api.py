from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from restaurant.models import Menu, Booking
from datetime import datetime


class APITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='tester', password='StrongPass123')
        self.client = APIClient()

    def authenticate(self):
        url = reverse('token_obtain_pair')
        res = self.client.post(url, {'username': 'tester', 'password': 'StrongPass123'}, format='json')
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        token = res.data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')

    def test_registration(self):
        url = reverse('registration')
        res = self.client.post(url, {'username': 'newuser', 'email': 'new@example.com', 'password': 'NewPass123!'}, format='json')
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        self.assertEqual(res.data['username'], 'newuser')

    def test_menu_crud(self):
        # List should be accessible without auth
        list_url = '/api/menu/'
        res = self.client.get(list_url)
        self.assertEqual(res.status_code, status.HTTP_200_OK)

        # Create requires auth
        self.authenticate()
        create_res = self.client.post(list_url, {
            'name': 'Soup', 'description': 'Hot', 'price': '8.90', 'image_url': ''
        }, format='json')
        self.assertEqual(create_res.status_code, status.HTTP_201_CREATED)
        item_id = create_res.data['id']

        detail_url = f'/api/menu/{item_id}/'
        get_res = self.client.get(detail_url)
        self.assertEqual(get_res.status_code, status.HTTP_200_OK)

        put_res = self.client.put(detail_url, {
            'name': 'Soup XL', 'description': 'Hotter', 'price': '10.00', 'image_url': ''
        }, format='json')
        self.assertEqual(put_res.status_code, status.HTTP_200_OK)
        self.assertEqual(put_res.data['name'], 'Soup XL')

        del_res = self.client.delete(detail_url)
        self.assertEqual(del_res.status_code, status.HTTP_204_NO_CONTENT)

    def test_bookings_crud(self):
        self.authenticate()
        list_url = '/api/bookings/'
        create_res = self.client.post(list_url, {
            'name': 'Jane', 'no_of_guests': 4, 'booking_date': datetime(2025, 1, 1, 18, 0).isoformat()
        }, format='json')
        self.assertEqual(create_res.status_code, status.HTTP_201_CREATED)
        booking_id = create_res.data['id']

        detail_url = f'/api/bookings/{booking_id}/'
        get_res = self.client.get(detail_url)
        self.assertEqual(get_res.status_code, status.HTTP_200_OK)

        patch_res = self.client.patch(detail_url, { 'no_of_guests': 5 }, format='json')
        self.assertEqual(patch_res.status_code, status.HTTP_200_OK)
        self.assertEqual(patch_res.data['no_of_guests'], 5)

        del_res = self.client.delete(detail_url)
        self.assertEqual(del_res.status_code, status.HTTP_204_NO_CONTENT)

