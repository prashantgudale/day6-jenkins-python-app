import unittest
from app import welcome

class TestApp(unittest.TestCase):

    def test_welcome(self):
        self.assertEqual(
            welcome(),
            "Hello from Jenkins CI/CD!"
        )

if __name__ == "__main__":
    unittest.main()
