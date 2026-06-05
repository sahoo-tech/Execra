from core.physical.domains.cooking_engine import CookingEngine


class PhysicalPipeline:
    def __init__(self):
        
        self.cooking_engine = CookingEngine()

    def process(self, task_type, detections, ocr_text, hand_results=[]):
        
        if task_type == "cooking":
            return self.cooking_engine.analyze(detections, ocr_text, hand_results)
        
        
        return {
            'current_step': 'Unknown pipeline task',
            'criticality_level': 'normal',
            'criticality_message': ''
        }