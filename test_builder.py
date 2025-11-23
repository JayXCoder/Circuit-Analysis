import tkinter as tk
from gui.builder_view import BuilderView

def run_test():
    root = tk.Tk()
    root.withdraw()  # hide main window
    view = BuilderView(root)
    # Add a voltage source and two resistors programmatically
    view.components = [
        {'type': 'V', 'name': 'V1', 'value': 12},
        {'type': 'R', 'name': 'R1', 'value': 10},
        {'type': 'R', 'name': 'R2', 'value': 10},
    ]
    # Test SymPy solver
    try:
        view.solve_sympy()
        print('SymPy results:\n', view.results_text.get('1.0', tk.END))
    except Exception as e:
        print('SymPy error:', e)
    # Test PySpice validator
    try:
        view.solve_spice()
        print('PySpice results:\n', view.results_text.get('1.0', tk.END))
    except Exception as e:
        print('PySpice error:', e)

if __name__ == '__main__':
    run_test()
