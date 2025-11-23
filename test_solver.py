from logic.circuit_solver import CircuitSolver
from logic.problem_bank import ProblemBank

def test_solver():
    solver = CircuitSolver()
    bank = ProblemBank()
    
    print("Testing Circuit Solver...")
    
    # Test Problem 1
    p1 = bank.get_problem(1)
    print(f"Problem 1: {p1['description']}")
    result1 = solver.solve_circuit(p1['circuit_def'])
    print(f"Result: {result1}")
    
    expected_I = 12 / (4 + 2) # 2.0
    if result1['I_total'] == expected_I:
        print("PASS: Problem 1 Current calculation correct.")
    else:
        print(f"FAIL: Problem 1. Expected {expected_I}, got {result1['I_total']}")

    # Test Problem 2
    p2 = bank.get_problem(2)
    print(f"\nProblem 2: {p2['description']}")
    result2 = solver.solve_circuit(p2['circuit_def'])
    print(f"Result: {result2}")
    
    expected_V_R2 = (24 / (10 + 2)) * 2 # 4.0
    if result2['V_R2'] == expected_V_R2:
        print("PASS: Problem 2 Voltage drop calculation correct.")
    else:
        print(f"FAIL: Problem 2. Expected {expected_V_R2}, got {result2['V_R2']}")

if __name__ == "__main__":
    test_solver()
