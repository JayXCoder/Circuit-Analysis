import random

class ProblemBank:
    def __init__(self):
        self.problem_counter = 0

    def generate_problem(self, difficulty='easy'):
        self.problem_counter += 1
        
        # Random values
        v_val = random.randint(5, 24) * 2 # Even numbers for easier division
        r1_val = random.randint(1, 10)
        r2_val = random.randint(1, 10)
        
        # Randomly choose question type
        q_type = random.choice(['current', 'voltage_drop'])
        
        circuit_def = {
            'topology': 'series',
            'components': [
                {'type': 'V', 'name': 'V1', 'value': v_val},
                {'type': 'R', 'name': 'R1', 'value': r1_val},
                {'type': 'R', 'name': 'R2', 'value': r2_val}
            ]
        }
        
        if q_type == 'current':
            return {
                'id': self.problem_counter,
                'description': 'Calculate the total current in this series circuit.',
                'circuit_def': circuit_def,
                'question': 'What is the total current (I) in Amperes?',
                'target_variable': 'I_total',
                'unit': 'A'
            }
        else:
            # Voltage drop across random resistor
            target_r = random.choice(['R1', 'R2'])
            return {
                'id': self.problem_counter,
                'description': f'Find the voltage drop across {target_r}.',
                'circuit_def': circuit_def,
                'question': f'What is the voltage across {target_r} (V_{target_r}) in Volts?',
                'target_variable': f'V_{target_r}',
                'unit': 'V'
            }

    def get_problem(self, problem_id):
        # Legacy support or specific retrieval if needed
        # For now, just generate a new one to simulate "getting" a problem
        return self.generate_problem()

    def get_all_problems(self):
        return [] # Not used in random mode
