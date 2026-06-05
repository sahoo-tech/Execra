import re

class CookingEngine:
    def __init__(self):
        # Built-in step templates
        self.templates = ["pasta", "stir-fry", "baking", "salad", "omelette"]
        self.threshold_temp_f= 400
        self.threshold_temp_c= 200
        
        


    def analyze(self, detections: list, ocr_text: str, hand_results: list):
        """
        Analyzes cooking tasks based on object detections, recipe OCR, and hand positions.
        """
        detected_items= set(detections)
        current_step = 'Unknown step'
        criticality_level= 'normal'
        criticality_message= ' '


        text_lower= ocr_text.lower()


        if {'knife', 'cutting board'}.issubset(detected_items):
            current_step = 'PREP: Cutting ingredients'

        # PASTA
        elif {'uncooked pasta','pot', 'stove'}.issubset(detected_items):
            current_step= 'PASTA: Adding pasta to water'
        elif {'pot', 'stove'}.issubset(detected_items):
            current_step= 'PASTA: Boiling water'
        elif {'strainer','sink', 'pot'}.issubset(detected_items):
            current_step= 'PASTA: Draining water'
        elif {'saucepan','ladle', 'stove'}.issubset(detected_items):
            current_step= 'PASTA: Simmering and preparing the sauce'
        elif {'saucepan','pasta', 'tongs'}.issubset(detected_items):
            current_step= 'PASTA: Combining pasta with sauce'

        #STIR-FRY
        elif {'pan','spatula', 'stove'}.issubset(detected_items):
            current_step= 'STIR-FRY: Frying of protiens and vegetables'
        elif {'pan','oil'}.issubset(detected_items):
            current_step= 'STIR-FRY: Sauteing in garlic and oil'
        elif {'sauce','pan'}.issubset(detected_items):
            current_step= 'STIR-FRY: Adding sauce for thickening'

        #SALAD
        elif {'dressing','mixing bowl'}.issubset(detected_items):
            current_step= 'SALAD: Emulsifying dressing'
        elif {'tongs','mixing bowl'}.issubset(detected_items):
            current_step= 'SALAD: Tossing ingredients and dressing'



        elif {'whisk','mixing bowl'}.issubset(detected_items):
            if 'egg' in text_lower or 'omelette' in text_lower:
                  current_step= 'OMELETTE: Whisking eggs and seasoning'
            else:
                   current_step= 'BAKING: Mixing dough'


        #BAKING
        
        elif {'baking tray','parchment paper'}.issubset(detected_items):
            current_step= 'BAKING: Greasing and preparing the baking pan'
        elif {'baking tray','oven'}.issubset(detected_items):
            current_step= 'BAKING: Baking inside oven'

        #OMELETTE
       
        elif {'pan','spatula', 'stove'}.issubset(detected_items):
            current_step= 'OMELETTE: Flipping and folding the omelette'
        elif {'pan','stove'}.issubset(detected_items):
            current_step= 'OMELETTE: Puring eggs into hot pan'
        
        detected_temp = 0.0
        temp_match= re.findall(r'(\d+)\s*°?[FfCc]', ocr_text)
        for match in temp_match:
            detected_temp= float(match)
            

        if 'F' in ocr_text.upper() and detected_temp> self.threshold_temp_f:
            criticality_level= 'CRITICAL'
            criticality_message= f'High temperature detected({detected_temp} °F)'
        if 'C' in ocr_text.upper() and detected_temp> self.threshold_temp_c:
            criticality_level= 'CRITICAL'
            criticality_message= f'High temperature detected({detected_temp} °C)'

        return {
            'current_step': current_step,
            'criticality_level' : criticality_level,
            'criticality_message': criticality_message
        }
    
    

