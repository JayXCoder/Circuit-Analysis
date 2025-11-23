"""
Learning Modules for DC Circuit Analysis
Provides structured lessons and problems for:
- Kirchhoff's Voltage Law (KVL)
- Kirchhoff's Current Law (KCL)
- Mesh Analysis
- Nodal Analysis
"""

class LearningModule:
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.lessons = []
        self.current_lesson = 0
    
    def add_lesson(self, lesson):
        self.lessons.append(lesson)
    
    def get_current_lesson(self):
        if self.current_lesson < len(self.lessons):
            return self.lessons[self.current_lesson]
        return None
    
    def next_lesson(self):
        if self.current_lesson < len(self.lessons) - 1:
            self.current_lesson += 1
            return True
        return False
    
    def previous_lesson(self):
        if self.current_lesson > 0:
            self.current_lesson -= 1
            return True
        return False
    
    def reset(self):
        self.current_lesson = 0


class Lesson:
    def __init__(self, title, theory, example, problems):
        self.title = title
        self.theory = theory  # Text explanation
        self.example = example  # Worked example
        self.problems = problems  # List of practice problems


def create_kvl_module():
    """Create Kirchhoff's Voltage Law learning module"""
    module = LearningModule(
        "Kirchhoff's Voltage Law (KVL)",
        "Learn how to apply KVL to analyze circuit loops"
    )
    
    # Lesson 1: Introduction to KVL
    lesson1 = Lesson(
        title="Introduction to KVL",
        theory="""
Kirchhoff's Voltage Law (KVL) states:
The sum of all voltages around any closed loop in a circuit equals zero.

∑V = 0

This means:
- Voltage rises (sources) are positive
- Voltage drops (resistors) are negative
- Going around a complete loop, rises = drops
        """,
        example={
            'description': 'Simple series circuit with one voltage source and two resistors',
            'circuit_def': {
                'topology': 'series',
                'components': [
                    {'type': 'V', 'name': 'V1', 'value': 12},
                    {'type': 'R', 'name': 'R1', 'value': 4},
                    {'type': 'R', 'name': 'R2', 'value': 2}
                ]
            },
            'solution_steps': [
                '1. Identify the loop: V1 → R1 → R2 → back to V1',
                '2. Apply KVL: +V1 - V_R1 - V_R2 = 0',
                '3. Calculate: 12V - V_R1 - V_R2 = 0',
                '4. Using Ohm\'s Law: V = IR',
                '5. Total current I = 12V / (4Ω + 2Ω) = 2A',
                '6. V_R1 = 2A × 4Ω = 8V',
                '7. V_R2 = 2A × 2Ω = 4V',
                '8. Verify: 12V - 8V - 4V = 0 ✓'
            ]
        },
        problems=[
            {
                'id': 1,
                'description': 'Apply KVL to find the current',
                'circuit_def': {
                    'topology': 'series',
                    'components': [
                        {'type': 'V', 'name': 'V1', 'value': 24},
                        {'type': 'R', 'name': 'R1', 'value': 6},
                        {'type': 'R', 'name': 'R2', 'value': 6}
                    ]
                },
                'question': 'What is the total current (I) in Amperes?',
                'target_variable': 'I_total',
                'unit': 'A',
                'hint': 'Use KVL: V1 = V_R1 + V_R2, then I = V1 / (R1 + R2)'
            },
            {
                'id': 2,
                'description': 'Find voltage drop across R1',
                'circuit_def': {
                    'topology': 'series',
                    'components': [
                        {'type': 'V', 'name': 'V1', 'value': 18},
                        {'type': 'R', 'name': 'R1', 'value': 3},
                        {'type': 'R', 'name': 'R2', 'value': 6}
                    ]
                },
                'question': 'What is the voltage across R1 (V_R1) in Volts?',
                'target_variable': 'V_R1',
                'unit': 'V',
                'hint': 'First find I = V1 / (R1 + R2), then V_R1 = I × R1'
            }
        ]
    )
    
    module.add_lesson(lesson1)
    return module


def create_kcl_module():
    """Create Kirchhoff's Current Law learning module"""
    module = LearningModule(
        "Kirchhoff's Current Law (KCL)",
        "Learn how to apply KCL to analyze circuit nodes"
    )
    
    lesson1 = Lesson(
        title="Introduction to KCL",
        theory="""
Kirchhoff's Current Law (KCL) states:
The sum of all currents entering a node equals the sum of all currents leaving that node.

∑I_in = ∑I_out

Or equivalently: ∑I = 0 (with sign convention)

This is based on conservation of charge - charge cannot accumulate at a node.
        """,
        example={
            'description': 'Node with three branches',
            'solution_steps': [
                '1. Identify the node',
                '2. Label currents entering (+) and leaving (-)',
                '3. Apply KCL: I_in1 + I_in2 = I_out',
                '4. Solve for unknown current'
            ]
        },
        problems=[
            {
                'id': 1,
                'description': 'Simple KCL problem',
                'circuit_def': {
                    'topology': 'series',
                    'components': [
                        {'type': 'V', 'name': 'V1', 'value': 12},
                        {'type': 'R', 'name': 'R1', 'value': 4}
                    ]
                },
                'question': 'What is the current through R1?',
                'target_variable': 'I_R1',
                'unit': 'A',
                'hint': 'In a series circuit, current is the same everywhere'
            }
        ]
    )
    
    module.add_lesson(lesson1)
    return module


def get_all_modules():
    """Return all available learning modules"""
    return {
        'kvl': create_kvl_module(),
        'kcl': create_kcl_module(),
        # 'mesh': create_mesh_module(),  # TODO: Implement
        # 'nodal': create_nodal_module()  # TODO: Implement
    }
