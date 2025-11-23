import tkinter as tk
from tkinter import ttk, messagebox
from gui.components import VoltageSource, Resistor, Wire
from logic.circuit_solver import CircuitSolver
from logic.spice_validator import SpiceValidator

class VisualBuilderView(tk.Frame):
    def __init__(self, parent, on_back=None):
        super().__init__(parent)
        self.on_back = on_back
        self.solver = CircuitSolver()
        self.validator = SpiceValidator()
        
        # Circuit state
        self.components = []
        self.wires = []
        self.selected_component = None
        self.drag_start = None
        self.component_counter = {'V': 0, 'R': 0}
        
        # Wire drawing state
        self.wire_mode = False
        self.wire_start_terminal = None
        self.temp_wire = None
        
        self.setup_ui()

    def setup_ui(self):
        # Header
        header_frame = ttk.Frame(self)
        header_frame.pack(fill=tk.X, pady=10)
        
        if self.on_back:
            ttk.Button(header_frame, text="< Back", command=self.on_back).pack(side=tk.LEFT, padx=10)
            
        ttk.Label(header_frame, text="Visual Circuit Builder", font=("Helvetica", 16, "bold")).pack(side=tk.LEFT, padx=10)

        # Main content: Toolbar + Canvas + Results
        content_frame = ttk.Frame(self)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left Toolbar - Component Palette
        toolbar = ttk.LabelFrame(content_frame, text="Component Palette", padding=10)
        toolbar.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        
        ttk.Label(toolbar, text="Components:", font=("Arial", 10, "bold")).pack(pady=5)
        
        # Voltage Source Button
        v_btn = tk.Button(toolbar, text="⊕\nVoltage\nSource", 
                         bg="lightblue", width=10, height=3,
                         command=lambda: self.add_component_at_center('V'))
        v_btn.pack(pady=5)
        
        # Resistor Button
        r_btn = tk.Button(toolbar, text="▭\nResistor", 
                         bg="lightgreen", width=10, height=3,
                         command=lambda: self.add_component_at_center('R'))
        r_btn.pack(pady=5)
        
        # Wire Tool Button
        self.wire_btn = tk.Button(toolbar, text="━\nWire Tool", 
                         bg="lightyellow", width=10, height=3,
                         command=self.toggle_wire_mode)
        self.wire_btn.pack(pady=5)
        
        self.mode_label = ttk.Label(toolbar, text="Mode: Select", font=("Arial", 9, "bold"))
        self.mode_label.pack(pady=5)
        
        ttk.Separator(toolbar, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=10)
        
        ttk.Label(toolbar, text="Actions:", font=("Arial", 10, "bold")).pack(pady=5)
        
        ttk.Button(toolbar, text="Delete Selected", command=self.delete_selected).pack(fill=tk.X, pady=5)
        ttk.Button(toolbar, text="Clear All", command=self.clear_all).pack(fill=tk.X, pady=5)
        
        ttk.Separator(toolbar, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=10)
        
        ttk.Button(toolbar, text="Solve (SymPy)", command=self.solve_sympy).pack(fill=tk.X, pady=5)
        ttk.Button(toolbar, text="Validate (PySpice)", command=self.solve_spice).pack(fill=tk.X, pady=5)
        ttk.Button(toolbar, text="Generate Problem", command=self.generate_problem).pack(fill=tk.X, pady=5)

        # Center Canvas
        canvas_frame = ttk.Frame(content_frame)
        canvas_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        ttk.Label(canvas_frame, text="Canvas - Click Wire Tool, then click component terminals to connect", 
                 font=("Arial", 9)).pack()
        
        self.canvas = tk.Canvas(canvas_frame, bg="white", relief="sunken", borderwidth=2)
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        # Draw grid
        self.draw_grid()
        
        # Bind mouse events
        self.canvas.bind("<Button-1>", self.on_canvas_click)
        self.canvas.bind("<B1-Motion>", self.on_canvas_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_canvas_release)
        self.canvas.bind("<Double-Button-1>", self.on_canvas_double_click)
        self.canvas.bind("<Motion>", self.on_canvas_motion)
        
        # Right Results Panel
        results_frame = ttk.LabelFrame(content_frame, text="Results", padding=10)
        results_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=(10, 0))
        
        self.results_text = tk.Text(results_frame, width=30, height=20, font=("Courier", 9))
        self.results_text.pack(fill=tk.BOTH, expand=True)
        self.results_text.insert(tk.END, "Instructions:\n\n1. Add components\n2. Click Wire Tool\n3. Click terminals to connect\n4. Double-click to edit values\n5. Click Solve")

    def draw_grid(self):
        """Draw background grid"""
        w = self.canvas.winfo_reqwidth() or 600
        h = self.canvas.winfo_reqheight() or 400
        
        # Draw grid lines every 50 pixels
        for i in range(0, w, 50):
            self.canvas.create_line(i, 0, i, h, fill="lightgray", tags="grid")
        for i in range(0, h, 50):
            self.canvas.create_line(0, i, w, i, fill="lightgray", tags="grid")

    def add_component_at_center(self, comp_type):
        """Add component at canvas center"""
        w = self.canvas.winfo_width() or 600
        h = self.canvas.winfo_height() or 400
        x, y = w // 2, h // 2
        
        # Offset if multiple components
        offset = len(self.components) * 30
        x += offset
        y += offset
        
        self.add_component(comp_type, x, y)

    def add_component(self, comp_type, x, y):
        """Add a component to the canvas"""
        self.component_counter[comp_type] += 1
        name = f"{comp_type}{self.component_counter[comp_type]}"
        
        if comp_type == 'V':
            component = VoltageSource(self.canvas, x, y, name, value=12)
        elif comp_type == 'R':
            component = Resistor(self.canvas, x, y, name, value=10)
        else:
            return
        
        self.components.append(component)

    def toggle_wire_mode(self):
        """Toggle wire drawing mode"""
        self.wire_mode = not self.wire_mode
        if self.wire_mode:
            self.wire_btn.config(bg="orange")
            self.mode_label.config(text="Mode: Wire Tool")
            # Deselect all components
            for comp in self.components:
                comp.set_selected(False)
            self.selected_component = None
        else:
            self.wire_btn.config(bg="lightyellow")
            self.mode_label.config(text="Mode: Select")
            # Cancel any in-progress wire
            if self.wire_start_terminal:
                self.wire_start_terminal = None
                if self.temp_wire:
                    self.canvas.delete(self.temp_wire)
                    self.temp_wire = None

    def on_canvas_click(self, event):
        """Handle canvas click - select component or draw wire"""
        if self.wire_mode:
            self.handle_wire_click(event)
        else:
            # Selection mode - deselect all
            for comp in self.components:
                comp.set_selected(False)
            
            self.selected_component = None
            
            # Find clicked component
            for comp in self.components:
                if comp.contains_point(event.x, event.y):
                    comp.set_selected(True)
                    self.selected_component = comp
                    self.drag_start = (event.x, event.y)
                    break

    def handle_wire_click(self, event):
        """Handle click in wire drawing mode"""
        # Find if clicked on a component terminal
        for comp in self.components:
            if comp.contains_point(event.x, event.y):
                terminals = comp.get_terminals()
                # Find closest terminal
                min_dist = float('inf')
                closest_terminal = None
                for terminal in terminals:
                    dist = ((event.x - terminal[0])**2 + (event.y - terminal[1])**2)**0.5
                    if dist < 15 and dist < min_dist:  # Within 15 pixels
                        min_dist = dist
                        closest_terminal = (terminal, comp)
                
                if closest_terminal:
                    if self.wire_start_terminal is None:
                        # Start wire
                        self.wire_start_terminal = closest_terminal
                        self.mode_label.config(text="Mode: Drawing Wire...")
                    else:
                        # End wire
                        start_pos, start_comp = self.wire_start_terminal
                        end_pos, end_comp = closest_terminal
                        
                        # Create wire
                        wire = Wire(self.canvas, start_pos, end_pos)
                        wire.start_component = start_comp
                        wire.end_component = end_comp
                        self.wires.append(wire)
                        
                        # Reset
                        self.wire_start_terminal = None
                        if self.temp_wire:
                            self.canvas.delete(self.temp_wire)
                            self.temp_wire = None
                        self.mode_label.config(text="Mode: Wire Tool")
                    return
        
        # Clicked on empty space - cancel wire
        if self.wire_start_terminal:
            self.wire_start_terminal = None
            if self.temp_wire:
                self.canvas.delete(self.temp_wire)
                self.temp_wire = None
            self.mode_label.config(text="Mode: Wire Tool")

    def on_canvas_motion(self, event):
        """Handle mouse motion for wire preview"""
        if self.wire_mode and self.wire_start_terminal:
            # Show wire preview
            if self.temp_wire:
                self.canvas.delete(self.temp_wire)
            start_pos, _ = self.wire_start_terminal
            self.temp_wire = self.canvas.create_line(
                start_pos[0], start_pos[1], event.x, event.y,
                width=2, fill="gray", dash=(4, 4)
            )

    def on_canvas_drag(self, event):
        """Handle dragging component"""
        if self.selected_component and self.drag_start and not self.wire_mode:
            dx = event.x - self.drag_start[0]
            dy = event.y - self.drag_start[1]
            self.selected_component.move(dx, dy)
            self.drag_start = (event.x, event.y)
            
            # Update connected wires
            self.update_wires_for_component(self.selected_component)

    def update_wires_for_component(self, component):
        """Update wires connected to a component when it moves"""
        for wire in self.wires:
            if hasattr(wire, 'start_component') and wire.start_component == component:
                terminals = component.get_terminals()
                wire.start_pos = terminals[0]
                wire.draw()
            elif hasattr(wire, 'end_component') and wire.end_component == component:
                terminals = component.get_terminals()
                wire.end_pos = terminals[-1]
                wire.draw()

    def on_canvas_release(self, event):
        """Handle mouse release"""
        self.drag_start = None

    def on_canvas_double_click(self, event):
        """Handle double-click - edit component"""
        for comp in self.components:
            if comp.contains_point(event.x, event.y):
                comp.edit_value()
                break

    def delete_selected(self):
        """Delete selected component"""
        if self.selected_component:
            self.selected_component.delete()
            self.components.remove(self.selected_component)
            self.selected_component = None

    def clear_all(self):
        """Clear all components and wires"""
        for comp in self.components:
            comp.delete()
        for wire in self.wires:
            wire.delete()
        self.components = []
        self.wires = []
        self.selected_component = None
        self.wire_start_terminal = None
        if self.temp_wire:
            self.canvas.delete(self.temp_wire)
            self.temp_wire = None
        self.results_text.delete(1.0, tk.END)
        self.results_text.insert(tk.END, "Circuit cleared.")

    def solve_sympy(self):
        """Solve circuit using SymPy"""
        circuit_def = self.build_circuit_definition()
        if not circuit_def:
            return
        
        try:
            results = self.solver.solve_circuit(circuit_def)
            self.display_results(results, "SymPy")
        except Exception as e:
            messagebox.showerror("Error", f"Solver error: {str(e)}")

    def solve_spice(self):
        """Validate circuit using PySpice"""
        circuit_def = self.build_circuit_definition()
        if not circuit_def:
            return
        
        results = self.validator.validate_circuit(circuit_def)
        if 'error' in results:
            messagebox.showerror("PySpice Error", results['error'])
        else:
            self.display_results(results, "PySpice")

    def generate_problem(self):
        """Generate a problem from current circuit"""
        circuit_def = self.build_circuit_definition()
        if not circuit_def:
            return
        
        # Find components with unknown values
        unknowns = [comp for comp in self.components if comp.value is None]
        
        if not unknowns:
            messagebox.showinfo("No Unknowns", 
                              "Set some component values to blank to create a problem!")
            return
        
        # Solve to get answers
        try:
            solution = self.solver.solve_circuit(circuit_def)
            
            problem_text = "=== Generated Problem ===\n\n"
            problem_text += "Given:\n"
            for comp in self.components:
                if comp.value is not None:
                    problem_text += f"  {comp.name} = {comp.value}{comp.get_unit()}\n"
            
            problem_text += "\nFind:\n"
            for comp in unknowns:
                problem_text += f"  {comp.name} = ?\n"
            
            problem_text += "\n=== Solution ===\n"
            for key, val in solution.items():
                problem_text += f"{key} = {val:.2f}\n"
            
            self.results_text.delete(1.0, tk.END)
            self.results_text.insert(tk.END, problem_text)
            
        except Exception as e:
            messagebox.showerror("Error", f"Cannot generate problem: {str(e)}")

    def build_circuit_definition(self):
        """Build circuit definition from components"""
        if not self.components:
            messagebox.showwarning("Empty Circuit", "Add some components first!")
            return None
        
        # For now, assume series topology
        # In a full implementation, you'd analyze wire connections
        components_list = []
        
        for comp in self.components:
            comp_type = 'V' if isinstance(comp, VoltageSource) else 'R'
            # Use default value if not set
            value = comp.value if comp.value is not None else (12 if comp_type == 'V' else 10)
            components_list.append({
                'type': comp_type,
                'name': comp.name,
                'value': value
            })
        
        return {
            'topology': 'series',
            'components': components_list
        }

    def display_results(self, results, source):
        """Display results in text area"""
        self.results_text.delete(1.0, tk.END)
        self.results_text.insert(tk.END, f"=== {source} Results ===\n\n")
        for key, val in results.items():
            if isinstance(val, (int, float)):
                self.results_text.insert(tk.END, f"{key} = {val:.3f}\n")
            else:
                self.results_text.insert(tk.END, f"{key} = {val}\n")
