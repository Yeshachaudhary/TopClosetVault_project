from django.test import TestCase
from django.urls import reverse


class PublicPageTests(TestCase):

    def test_public_pages(self):

        pages = [
            ('home', 'core/home.html'),
            ('about', 'core/about.html'),
            ('contact', 'core/contact.html'),
            ('consignment', 'core/consignment.html'),
            ('support', 'core/support.html'),
            ('shop', 'core/shop.html'),
            ('register', 'core/register.html'),
            ('consignment_enquiry',
             'core/consignment_enquiry.html'),
        ]

        for url_name, template in pages:

            with self.subTest(page=url_name):

                response = self.client.get(reverse(url_name))

                self.assertEqual(response.status_code, 200)
                self.assertTemplateUsed(response, template)
                self.assertTemplateUsed(response, 'base.html')

    def test_shop_category_filter(self):

        response = self.client.get(
            reverse('shop'),
            {'category': 'handbags'}
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['products']), 1)

    def test_shop_search(self):

        response = self.client.get(
            reverse('shop'),
            {'q': 'heels'}
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Elegant Designer Heels')

        self.assertEqual(len(response.context['products']), 1)

    def test_shop_no_results(self):

        response = self.client.get(
            reverse('shop'),
            {'q': 'unknownproduct'}
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'No products found')

    def test_home_featured_products(self):

        response = self.client.get(reverse('home'))

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            len(response.context['featured_products']), 3
        )

        self.assertContains(response, 'Featured Pieces')

        self.assertContains(
            response, 'Classic Leather Handbag'
        )