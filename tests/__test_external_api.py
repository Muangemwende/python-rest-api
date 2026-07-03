import unittest
import requests

class TestExternalAPI(unittest.TestCase):

    def test_api(self):

        response = requests.get(
            "https://world.openfoodfacts.org/api/v0/product/737628064502.json"
        )

        self.assertEqual(response.status_code,200)

if __name__=="__main__":
    unittest.main().