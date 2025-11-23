import logging
from PySpice.Spice.Netlist import Circuit
from PySpice.Unit import u_V, u_Ohm, u_A

class SpiceValidator:
    def __init__(self):
        # Disable PySpice logging to console
        logging.getLogger('PySpice').setLevel(logging.WARNING)
        
        # Set path to NGSPICE DLL
        import os
        import platform
        from PySpice.Spice.NgSpice.Shared import NgSpiceShared
        
        # Common installation path for Spice64
        dll_path = r"C:\Spice64_dll\dll-vs\ngspice.dll"
        if os.path.exists(dll_path):
             print(f"DEBUG: Found NGSPICE at {dll_path}")
             NgSpiceShared.LIBRARY_PATH = dll_path
             
             # Add to PATH to ensure dependencies are found (fixes error 0x7e)
             bin_dir = os.path.dirname(dll_path)
             os.environ["PATH"] += os.pathsep + bin_dir
        else:
             print(f"DEBUG: NGSPICE not found at {dll_path}")

    def validate_circuit(self, circuit_def):
        """
        Validates the circuit using PySpice/NGSPICE.
        Returns a dictionary of simulated values.
        """
        try:
            circuit = self._build_circuit(circuit_def)
            # This line will fail if NGSPICE is not installed
            simulator = circuit.simulator(temperature=25, nominal_temperature=25)
            analysis = simulator.operating_point()
            
            results = {}
            
            # Extract results based on topology
            # Note: PySpice node naming and component naming conventions apply
            
            if circuit_def['topology'] == 'series':
                # For series, we want current through source and voltages at nodes
                # In our simple series builder:
                # V1 is between Node 1 and GND (0)
                # R1 is between Node 1 and Node 2
                # R2 is between Node 2 and GND (0) ... wait, need dynamic node assignment
                
                # Let's extract node voltages
                for node in analysis.nodes.values():
                    results[f'V_node_{str(node)}'] = float(node)
                
                # Current is tricky in OP analysis without probing, 
                # but for V source, it's usually 'v1' branch current
                # Debug branches
                # print(f"DEBUG: Branches: {analysis.branches.keys()}")
                
                # Try lowercase 'v1' as PySpice often lowercases names
                if 'v1' in analysis.branches:
                    results['I_total'] = float(-analysis.branches['v1'])
                elif 'V1' in analysis.branches:
                    results['I_total'] = float(-analysis.branches['V1'])
                    
            return results
            
        except Exception as e:
            return {'error': str(e)}

    def _build_circuit(self, circuit_def):
        circuit = Circuit('Virtual Tutor Circuit')
        
        if circuit_def['topology'] == 'series':
            components = circuit_def['components']
            # Assume simple loop: V1 -> R1 -> R2 -> ... -> Rn -> GND
            
            # Find Source
            v_source = next((c for c in components if c['type'] == 'V'), None)
            resistors = [c for c in components if c['type'] == 'R']
            
            if not v_source:
                raise ValueError("No voltage source found")
                
            # V1 connected from Node 1 to GND (0)
            # Actually for a loop: GND -> V1 -> Node 1 -> R1 -> Node 2 -> R2 -> ... -> GND
            
            # Let's define nodes:
            # Node 0: GND
            # Node 1: After V1
            # Node 2: After R1
            # ...
            
            current_node = 1
            circuit.V(v_source['name'], current_node, circuit.gnd, v_source['value']@u_V)
            
            previous_node = current_node
            
            for i, r in enumerate(resistors):
                # If it's the last resistor, connect to GND
                if i == len(resistors) - 1:
                    next_node = circuit.gnd
                else:
                    current_node += 1
                    next_node = current_node
                
                circuit.R(r['name'], previous_node, next_node, r['value']@u_Ohm)
                previous_node = next_node
                
        return circuit
