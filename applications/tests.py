from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import JobApplication


User = get_user_model()


class JobApplicationViewsTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='alex', password='Strong-pass-123')
        self.client.force_login(self.user)

    def test_dashboard_requires_login(self):
        self.client.logout()

        response = self.client.get(reverse('applications:dashboard'))

        self.assertRedirects(response, f"{reverse('login')}?next={reverse('applications:dashboard')}")

    def test_dashboard_renders_for_authenticated_user(self):
        response = self.client.get(reverse('applications:dashboard'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Application pipeline')

    def test_create_application_belongs_to_current_user(self):
        response = self.client.post(reverse('applications:create'), {
            'company': 'Northstar',
            'position': 'Backend Engineer',
            'location': 'Remote',
            'applied_on': '2026-12-20',
            'status': JobApplication.Status.APPLIED,
            'job_url': 'https://example.com/jobs/1',
            'salary': '$100k',
            'notes': 'Follow up next week',
        })

        application = JobApplication.objects.get()
        self.assertRedirects(response, reverse('applications:list'))
        self.assertEqual(application.user, self.user)
        self.assertEqual(application.company, 'Northstar')

    def test_list_search_and_status_filters(self):
        JobApplication.objects.create(
            user=self.user,
            company='Northstar',
            position='Backend Engineer',
            status=JobApplication.Status.INTERVIEW,
        )
        JobApplication.objects.create(
            user=self.user,
            company='Paperplane',
            position='Product Designer',
            status=JobApplication.Status.APPLIED,
        )

        response = self.client.get(reverse('applications:list'), {
            'q': 'north',
            'status': JobApplication.Status.INTERVIEW,
        })

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            [application.company for application in response.context['applications']],
            ['Northstar'],
        )

    def test_user_cannot_edit_another_users_application(self):
        other_user = User.objects.create_user(username='sam', password='Strong-pass-123')
        application = JobApplication.objects.create(
            user=other_user,
            company='Private Co',
            position='Engineer',
        )

        response = self.client.get(
            reverse('applications:update', kwargs={'pk': application.pk})
        )

        self.assertEqual(response.status_code, 404)

    def test_user_can_delete_their_application(self):
        application = JobApplication.objects.create(
            user=self.user,
            company='Northstar',
            position='Backend Engineer',
        )

        response = self.client.post(
            reverse('applications:delete', kwargs={'pk': application.pk})
        )

        self.assertRedirects(response, reverse('applications:list'))
        self.assertFalse(JobApplication.objects.filter(pk=application.pk).exists())

    def test_signup_creates_account(self):
        self.client.logout()
        signup_url = reverse('accounts:signup')
        self.assertEqual(self.client.get(signup_url).status_code, 200)
        self.assertEqual(self.client.get(reverse('login')).status_code, 200)

        response = self.client.post(signup_url, {
            'username': 'new_user',
            'password1': 'a-secure-new-password-394',
            'password2': 'a-secure-new-password-394',
        })

        self.assertRedirects(response, reverse('login'))
        self.assertTrue(User.objects.filter(username='new_user').exists())
