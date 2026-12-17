
import unittest
from app import welcome

class TestApp(unittest.TestCase):

    def test_welcome(self):
        self.assertEqual(
            welcome(),
            "Hello from prashant gudale!"
        )

if __name__ == "__main__":
    unittest.main()

