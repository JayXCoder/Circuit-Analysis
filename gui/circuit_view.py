import tkinter as tk

class CircuitView(tk.Canvas):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        self.configure(bg="white")

    def draw_circuit(self, circuit_def):
        self.delete("all")
        if circuit_def['topology'] == 'series':
            self._draw_series(circuit_def['components'])
        else:
            self.create_text(200, 150, text="Unknown Topology")

    def _draw_series(self, components):
        # Simple loop layout
        # V source on left (x=50)
        # Resistors on top (y=50) and right (x=350) and bottom (y=250)
        
        # Coordinates
        left_x = 100
        right_x = 400
        top_y = 100
        bottom_y = 300
        
        # Draw main loop wires
        self.create_line(left_x, top_y, right_x, top_y, width=2) # Top
        self.create_line(right_x, top_y, right_x, bottom_y, width=2) # Right
        self.create_line(right_x, bottom_y, left_x, bottom_y, width=2) # Bottom
        self.create_line(left_x, bottom_y, left_x, top_y, width=2) # Left
        
        # Place components
        # Find V source
        v_source = next((c for c in components if c['type'] == 'V'), None)
        resistors = [c for c in components if c['type'] == 'R']
        
        if v_source:
            # Draw V source on Left vertical wire
            mid_y = (top_y + bottom_y) / 2
            self._draw_voltage_source(left_x, mid_y, v_source['name'], v_source['value'])

        # Distribute resistors
        # If 1 resistor: Top
        # If 2 resistors: Top, Right
        # If 3 resistors: Top, Right, Bottom
        
        positions = [
            ( (left_x + right_x)/2, top_y, 'horizontal' ),
            ( right_x, (top_y + bottom_y)/2, 'vertical' ),
            ( (left_x + right_x)/2, bottom_y, 'horizontal' )
        ]
        
        for i, r in enumerate(resistors):
            if i < len(positions):
                x, y, orient = positions[i]
                self._draw_resistor(x, y, r['name'], r['value'], orient)

    def _draw_voltage_source(self, x, y, name, value):
        # Clear wire behind it
        self.create_line(x, y-20, x, y+20, width=4, fill="white") 
        
        # Draw circle
        r = 20
        self.create_oval(x-r, y-r, x+r, y+r, width=2, outline="black", fill="white")
        
        # Signs
        self.create_text(x, y-10, text="+", font=("Arial", 12, "bold"))
        self.create_text(x, y+10, text="-", font=("Arial", 12, "bold"))
        
        # Label
        self.create_text(x-35, y, text=f"{name}\n{value}V", justify="right")

    def _draw_resistor(self, x, y, name, value, orientation):
        # Clear wire behind it
        if orientation == 'horizontal':
            self.create_line(x-20, y, x+20, y, width=4, fill="white")
            # Draw rectangle
            self.create_rectangle(x-20, y-10, x+20, y+10, width=2, outline="black", fill="white")
            # Label
            self.create_text(x, y-25, text=f"{name}\n{value}Ω")
        else:
            self.create_line(x, y-20, x, y+20, width=4, fill="white")
            # Draw rectangle
            self.create_rectangle(x-10, y-20, x+10, y+20, width=2, outline="black", fill="white")
            # Label
            self.create_text(x+25, y, text=f"{name}\n{value}Ω", justify="left")
