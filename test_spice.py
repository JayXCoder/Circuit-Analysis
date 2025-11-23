from logic.spice_validator import SpiceValidator

def test_spice():
    print("Testing PySpice Integration...")
    validator = SpiceValidator()
    
    # Test Circuit: V1=12V, R1=4, R2=2 (Series)
    # Expected: I = 2A
    circuit_def = {
        'topology': 'series',
        'components': [
            {'type': 'V', 'name': '1', 'value': 12}, # Name '1' for V1
            {'type': 'R', 'name': '1', 'value': 4},
            {'type': 'R', 'name': '2', 'value': 2}
        ]
    }
    
    print("Running simulation...")
    results = validator.validate_circuit(circuit_def)
    print(f"Results: {results}")
    
    if 'error' in results:
        print("FAIL: Simulation failed.")
        print("Note: Ensure NGSPICE is installed and accessible.")
    else:
        if 'I_total' in results and abs(results['I_total'] - 2.0) < 0.01:
            print("PASS: Simulation correct (I=2.0A)")
        else:
            print(f"FAIL: Expected I=2.0, got {results.get('I_total')}")

if __name__ == "__main__":
    test_spice()
