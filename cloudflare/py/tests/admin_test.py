import os
import unittest
from davidkhala.cf import Client


class AccountTestCase(unittest.TestCase):
    def setUp(self):
        api_token = os.environ.get('CLOUDFLARE_API_TOKEN')
        self.client = Client(api_token)

    def test_list(self):
        self.assertGreater(len(self.client.accounts), 0)
        print(self.client.accounts)


if __name__ == '__main__':
    unittest.main()
