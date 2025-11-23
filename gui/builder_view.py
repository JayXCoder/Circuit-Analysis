import tkinter as tk
from tkinter import ttk, messagebox
from logic.circuit_solver import CircuitSolver
from logic.spice_validator import SpiceValidator

class BuilderView(tk.Frame):
    def __init__(self, parent, on_back=None):
        super().__init__(parent)
        self.on_back = on_back
        self.solver = CircuitSolver()
        self.validator = SpiceValidator()
        self.components = [] # List of dicts: {'type': 'R', 'name': 'R1', 'value': 10, 'nodes': (1, 2)}
        
        self.setup_ui()

    def setup_ui(self):
        # Header
        header_frame = ttk.Frame(self)
        header_frame.pack(fill=tk.X, pady=10)
        
        if self.on_back:
            ttk.Button(header_frame, text="< Back", command=self.on_back).pack(side=tk.LEFT, padx=10)
            
        ttk.Label(header_frame, text="Circuit Builder (Helper Mode)", font=("Helvetica", 16, "bold")).pack(side=tk.LEFT, padx=10)

        # Main Content: Sidebar + Canvas
        content_frame = ttk.Frame(self)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Sidebar (Controls)
        sidebar = ttk.LabelFrame(content_frame, text="Components")
        sidebar.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        
        ttk.Button(sidebar, text="Add Resistor", command=self.add_resistor_dialog).pack(fill=tk.X, pady=5, padx=5)
        ttk.Button(sidebar, text="Add Voltage Source", command=self.add_voltage_dialog).pack(fill=tk.X, pady=5, padx=5)
        ttk.Separator(sidebar, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=10)
        ttk.Button(sidebar, text="Clear All", command=self.clear_circuit).pack(fill=tk.X, pady=5, padx=5)
        ttk.Button(sidebar, text="Solve (SymPy)", command=self.solve_sympy).pack(fill=tk.X, pady=5, padx=5)
        ttk.Button(sidebar, text="Validate (PySpice)", command=self.solve_spice).pack(fill=tk.X, pady=5, padx=5)

        # Canvas for display
        self.canvas = tk.Canvas(content_frame, bg="white", relief="sunken", borderwidth=2)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Results Area
        self.results_text = tk.Text(content_frame, height=10, width=30)
        self.results_text.pack(side=tk.RIGHT, fill=tk.Y, padx=(10, 0))
        self.results_text.insert(tk.END, "Results will appear here...")

    def add_resistor_dialog(self):
        self._add_component_dialog("Resistor", "R")

    def add_voltage_dialog(self):
        self._add_component_dialog("Voltage Source", "V")

    def _add_component_dialog(self, title, type_prefix):
        # Simple dialog to get value (MVP)
        # In a real app, this would be a proper dialog window
        # For this MVP, we'll just add a default component to test the flow
        count = len([c for c in self.components if c['type'] == type_prefix]) + 1
        name = f"{type_prefix}{count}"
        
        # Hardcoded simple series addition for MVP demo
        # If empty: Add V1
        # If V1 exists: Add R1
        # If R1 exists: Add R2
        
        if type_prefix == 'V':
            val = 12
        else:
            val = 10
            
        self.components.append({'type': type_prefix, 'name': name, 'value': val})
        self.draw_circuit()
        messagebox.showinfo("Added", f"Added {name} ({val})")

    def clear_circuit(self):
        self.components = []
        self.draw_circuit()
        self.results_text.delete(1.0, tk.END)

    def draw_circuit(self):
        self.canvas.delete("all")
        self.canvas.create_text(200, 20, text=f"Components: {len(self.components)}", anchor="w")
        
        y = 50
        for comp in self.components:
            text = f"{comp['name']}: {comp['value']}"
            if comp['type'] == 'R':
                text += " Ohm"
            else:
                text += " V"
            self.canvas.create_text(50, y, text=text, anchor="w")
            y += 30

    def solve_sympy(self):
        # Construct circuit definition for solver
        # Assuming series for MVP
        circuit_def = {
            'topology': 'series',
            'components': self.components
        }
        
        try:
            results = self.solver.solve_circuit(circuit_def)
            self._display_results(results, "SymPy")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def solve_spice(self):
        circuit_def = {
            'topology': 'series',
            'components': self.components
        }
        
        results = self.validator.validate_circuit(circuit_def)
        if 'error' in results:
            messagebox.showerror("PySpice Error", results['error'])
        else:
            self._display_results(results, "PySpice")

    def _display_results(self, results, source):
        self.results_text.delete(1.0, tk.END)
        self.results_text.insert(tk.END, f"--- {source} Results ---\n")
        for k, v in results.items():
            self.results_text.insert(tk.END, f"{k}: {v:.2f}\n")
