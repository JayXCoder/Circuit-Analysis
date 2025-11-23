import sympy

class CircuitSolver:
    def __init__(self):
        pass

    def solve_circuit(self, circuit_def):
        """
        Solves the circuit based on the definition.
        Currently supports: 'series' topology with 1 Voltage Source and N Resistors.
        
        circuit_def example:
        {
            'topology': 'series',
            'components': [
                {'type': 'V', 'name': 'V1', 'value': 10},
                {'type': 'R', 'name': 'R1', 'value': 5},
                {'type': 'R', 'name': 'R2', 'value': 5}
            ]
        }
        """
        if circuit_def['topology'] == 'series':
            return self._solve_series(circuit_def['components'])
        return {'error': 'Unsupported topology'}

    def _solve_series(self, components):
        # Identify total voltage and total resistance
        total_voltage = 0
        total_resistance = 0
        resistors = []

        for comp in components:
            if comp['type'] == 'V':
                total_voltage += comp['value']
            elif comp['type'] == 'R':
                total_resistance += comp['value']
                resistors.append(comp)
        
        # Calculate current I = V / R_total
        if total_resistance == 0:
            return {'error': 'Short circuit (R=0)'}
            
        I = total_voltage / total_resistance
        
        results = {
            'I_total': float(I),
            'V_total': float(total_voltage),
            'R_total': float(total_resistance)
        }

        # Calculate voltage drop across each resistor
        for r in resistors:
            v_drop = I * r['value']
            results[f'V_{r["name"]}'] = float(v_drop)
            results[f'I_{r["name"]}'] = float(I) # In series, current is same
            
        return results
