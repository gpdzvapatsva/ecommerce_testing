from django.test import TestCase
from .models import Products


# Testing the homepage
class PageTest1(TestCase):
    def test_index(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

# Testing products page
class PageTest2(TestCase):
    def test_products(self):
        response = self.client.get('/products/')
        self.assertEqual(response.status_code, 200)


class ProductsModelFieldTest(TestCase):
    def setUp(self):
        # Create a sample product
        self.product = Products(name="PawPaw",type="Fruit", cost=5.20, quantity=5 )

    def test_field_values(self):
        product = self.product
        # Check values
        self.assertEqual(product.name, "PawPaw")
        self.assertEqual(product.type, "Fruit")
        self.assertEqual(product.cost, 5.20)
        self.assertEqual(product.quantity, 5)
        self.assertEqual(product.image.name, "default.jpg")
        self.assertTrue(product.in_stock)

    def test_in_stock_true(self):
        self.product = Products(name="PawPaw",  type="Fruit", cost=1.0,quantity=5.20)
        self.assertTrue(self.product.in_stock)

    def test_in_stock_false(self):
        self.product = Products(name="PawPaw", type="Fruit", cost=1.0, quantity=0)
        self.assertFalse(self.product.in_stock)

