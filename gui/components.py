"""
Visual Circuit Builder - Component Classes
Supports drag-and-drop circuit construction
"""
import tkinter as tk
from tkinter import simpledialog

class Component:
    """Base class for circuit components"""
    def __init__(self, canvas, x, y, name, value=None):
        self.canvas = canvas
        self.x = x
        self.y = y
        self.name = name
        self.value = value
        self.selected = False
        self.items = []  # Canvas item IDs
        self.text_id = None
        
    def draw(self):
        """Override in subclasses"""
        pass
    
    def contains_point(self, x, y):
        """Check if point is inside component"""
        return (self.x - 30 < x < self.x + 30 and 
                self.y - 30 < y < self.y + 30)
    
    def move(self, dx, dy):
        """Move component by delta"""
        self.x += dx
        self.y += dy
        for item in self.items:
            self.canvas.move(item, dx, dy)
        if self.text_id:
            self.canvas.move(self.text_id, dx, dy)
    
    def set_selected(self, selected):
        """Highlight when selected"""
        self.selected = selected
        color = "red" if selected else "black"
        width = 3 if selected else 2
        
        # Only apply outline to shapes (oval, rectangle, line), not text
        for item in self.items:
            item_type = self.canvas.type(item)
            if item_type in ('oval', 'rectangle', 'line'):
                try:
                    self.canvas.itemconfig(item, outline=color, width=width)
                except:
                    pass  # Some items may not support these options
    
    def edit_value(self):
        """Open dialog to edit component value"""
        new_value = simpledialog.askstring(
            f"Edit {self.name}",
            f"Enter value for {self.name} (leave blank for unknown):",
            initialvalue=str(self.value) if self.value is not None else ""
        )
        if new_value is not None:
            self.value = float(new_value) if new_value.strip() else None
            self.update_label()
    
    def update_label(self):
        """Update component label"""
        if self.text_id:
            self.canvas.delete(self.text_id)
        label = f"{self.name}"
        if self.value is not None:
            label += f"\n{self.value}{self.get_unit()}"
        else:
            label += "\n?"
        self.text_id = self.canvas.create_text(
            self.x, self.y + 40, text=label, font=("Arial", 9)
        )
    
    def get_unit(self):
        """Override in subclasses"""
        return ""
    
    def delete(self):
        """Remove from canvas"""
        for item in self.items:
            self.canvas.delete(item)
        if self.text_id:
            self.canvas.delete(self.text_id)


class VoltageSource(Component):
    """Voltage source component"""
    def __init__(self, canvas, x, y, name="V1", value=12):
        super().__init__(canvas, x, y, name, value)
        self.draw()
    
    def draw(self):
        # Circle
        r = 25
        circle = self.canvas.create_oval(
            self.x - r, self.y - r, self.x + r, self.y + r,
            width=2, outline="black", fill="white"
        )
        self.items.append(circle)
        
        # Plus and minus signs
        plus = self.canvas.create_text(self.x, self.y - 10, text="+", font=("Arial", 12, "bold"))
        minus = self.canvas.create_text(self.x, self.y + 10, text="-", font=("Arial", 12, "bold"))
        self.items.extend([plus, minus])
        
        # Connection points (small circles)
        top_conn = self.canvas.create_oval(self.x-3, self.y-r-3, self.x+3, self.y-r+3, fill="blue")
        bot_conn = self.canvas.create_oval(self.x-3, self.y+r-3, self.x+3, self.y+r+3, fill="blue")
        self.items.extend([top_conn, bot_conn])
        
        self.update_label()
    
    def get_unit(self):
        return "V"
    
    def get_terminals(self):
        """Return terminal positions (positive, negative)"""
        return [(self.x, self.y - 25), (self.x, self.y + 25)]


class Resistor(Component):
    """Resistor component"""
    def __init__(self, canvas, x, y, name="R1", value=10):
        super().__init__(canvas, x, y, name, value)
        self.draw()
    
    def draw(self):
        # Rectangle
        rect = self.canvas.create_rectangle(
            self.x - 25, self.y - 10, self.x + 25, self.y + 10,
            width=2, outline="black", fill="white"
        )
        self.items.append(rect)
        
        # Connection points
        left_conn = self.canvas.create_oval(self.x-25-3, self.y-3, self.x-25+3, self.y+3, fill="blue")
        right_conn = self.canvas.create_oval(self.x+25-3, self.y-3, self.x+25+3, self.y+3, fill="blue")
        self.items.extend([left_conn, right_conn])
        
        self.update_label()
    
    def get_unit(self):
        return "Ω"
    
    def get_terminals(self):
        """Return terminal positions (left, right)"""
        return [(self.x - 25, self.y), (self.x + 25, self.y)]


class Wire:
    """Wire connecting two components"""
    def __init__(self, canvas, start_pos, end_pos):
        self.canvas = canvas
        self.start_pos = start_pos
        self.end_pos = end_pos
        self.line_id = None
        self.draw()
    
    def draw(self):
        if self.line_id:
            self.canvas.delete(self.line_id)
        self.line_id = self.canvas.create_line(
            self.start_pos[0], self.start_pos[1],
            self.end_pos[0], self.end_pos[1],
            width=2, fill="black"
        )
    
    def delete(self):
        if self.line_id:
            self.canvas.delete(self.line_id)
