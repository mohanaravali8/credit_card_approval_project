import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import app as app_module


class FallbackPredictionTests(unittest.TestCase):
    def setUp(self):
        self.client = app_module.app.test_client()

    def test_predict_route_returns_result_when_model_missing(self):
        response = self.client.post(
            '/predict',
            data={
                'gender': 'F',
                'own_car': 'N',
                'own_realty': 'Y',
                'children': '1',
                'income': '120000',
                'income_type': 'Working',
                'education': 'Higher education',
                'family_status': 'Married',
                'housing': 'House / apartment',
                'age': '35',
                'employment_status': 'employed',
                'years_employed': '8',
                'work_phone': '1',
                'phone': '0',
                'email': '1',
                'occupation': 'Laborers',
                'family_members': '3',
            }
        )

        self.assertEqual(response.status_code, 200)
        body = response.get_data(as_text=True)
        self.assertIn('Evaluation Assessment', body)
        self.assertNotIn('Model not loaded on server', body)


if __name__ == '__main__':
    unittest.main()
