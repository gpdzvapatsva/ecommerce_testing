from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from selenium import webdriver
import time
class ProductPageTest(StaticLiveServerTestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.driver = webdriver.Chrome()  # I downloaded the chromedriver
        cls.driver.implicitly_wait(360)

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()
        super().tearDownClass()

    def test_home_page_loads(self):
        """Testing our index page"""
        self.driver.get(self.live_server_url)
        time.sleep(1)
        self.assertIn("Fruit Shop Products", self.driver.title)
