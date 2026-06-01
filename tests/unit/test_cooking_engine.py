import unittest
from core.physical.domains.cooking_engine import CookingEngine

class TestCookingEngine(unittest.TestCase):
    def setUp(self):
        self.engine= CookingEngine()
    
    
    def test_prep_cutting_test(self):
        
        detections= ['knife', 'cutting board', 'tomato']
        ocr_text= "Slice the tomatoes" 

        result= self.engine.analyze( detections, ocr_text, [])
        self.assertEqual(result['current_step'], 'PREP: Cutting ingredients')
        self.assertEqual(result['criticality_level'], 'normal')

    def test_pasta_sequence(self):
        
        detections = ["uncooked pasta", "pot", "stove"]
        ocr_text = "Add the pasta to boiling water."
        
        result = self.engine.analyze(detections, ocr_text, [])
        
        self.assertEqual(result['current_step'], 'PASTA: Adding pasta to water')

    def test_mixing_bowl_tie_breaker_baking(self):
        detections = ["whisk", "mixing bowl", "flour"]
        ocr_text = "Mix the flour and sugar together."
        
        result = self.engine.analyze(detections, ocr_text, [])
        
        self.assertEqual(result['current_step'], 'BAKING: Mixing dough')

    def test_mixing_bowl_tie_breaker_omelette(self):
        detections = ["whisk", "mixing bowl"]
        ocr_text = "Whisk 3 large EGGS thoroughly." # Capitalized to test case-insensitivity
        
        result = self.engine.analyze(detections, ocr_text, [])
        
        self.assertEqual(result['current_step'], 'OMELETTE: Whisking eggs and seasoning')

    def test_critical_temperature_alert_fahrenheit(self):
        detections = ["baking tray", "oven"]
        ocr_text = "Preheat oven to 425°F."
        
        result = self.engine.analyze(detections, ocr_text, [])
        
        self.assertEqual(result['criticality_level'], 'CRITICAL')
        self.assertIn('High temperature detected', result['criticality_message'])

    def test_safe_temperature_celsius(self):
        detections = ["pan", "stove"]
        ocr_text = "Keep oil simmered at 150°C."
        
        result = self.engine.analyze(detections, ocr_text, [])
        
        self.assertEqual(result['criticality_level'], 'normal')

if __name__ == '__main__':
    unittest.main()


