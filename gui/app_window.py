import tkinter as tk
from tkinter import ttk, messagebox
from gui.circuit_view import CircuitView
from logic.problem_bank import ProblemBank
from logic.circuit_solver import CircuitSolver

class TutorApp:
    def __init__(self, root, on_back=None):
        self.root = root
        self.on_back = on_back
        self.problem_bank = ProblemBank()
        self.solver = CircuitSolver()
        self.current_problem = None
        self.current_problem_index = 0
        
        self.setup_ui()
        self.load_problem(1)

    def setup_ui(self):
        # Main container
        self.main_frame = ttk.Frame(self.root, padding="10")
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        # Header Frame
        header_frame = ttk.Frame(self.main_frame)
        header_frame.pack(fill=tk.X, pady=(0, 10))
        
        if self.on_back:
            back_btn = ttk.Button(header_frame, text="< Back", command=self.on_back)
            back_btn.pack(side=tk.LEFT)

        # Header
        self.header_label = ttk.Label(header_frame, text="Virtual Tutor", font=("Helvetica", 16, "bold"))
        self.header_label.pack(side=tk.LEFT, padx=20)

        # Problem Description
        self.desc_label = ttk.Label(self.main_frame, text="", wraplength=700, font=("Arial", 12))
        self.desc_label.pack(pady=5)

        # Circuit View
        self.circuit_view = CircuitView(self.main_frame, width=600, height=300, bg="white", relief="sunken", borderwidth=2)
        self.circuit_view.pack(pady=10)
        
        # Question Area
        self.question_frame = ttk.Frame(self.main_frame)
        self.question_frame.pack(fill=tk.X, pady=10)
        
        self.question_label = ttk.Label(self.question_frame, text="", font=("Arial", 11, "bold"))
        self.question_label.pack(anchor=tk.W)
        
        # Input Area
        self.input_frame = ttk.Frame(self.main_frame)
        self.input_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(self.input_frame, text="Answer: ").pack(side=tk.LEFT)
        self.answer_var = tk.StringVar()
        self.answer_entry = ttk.Entry(self.input_frame, textvariable=self.answer_var)
        self.answer_entry.pack(side=tk.LEFT, padx=5)
        self.unit_label = ttk.Label(self.input_frame, text="")
        self.unit_label.pack(side=tk.LEFT)
        
        self.check_button = ttk.Button(self.input_frame, text="Check Answer", command=self.check_answer)
        self.check_button.pack(side=tk.LEFT, padx=20)

        # Feedback Area
        self.feedback_label = ttk.Label(self.main_frame, text="", font=("Arial", 11))
        self.feedback_label.pack(pady=5)
        
        # Navigation
        self.nav_frame = ttk.Frame(self.main_frame)
        self.nav_frame.pack(fill=tk.X, pady=10)
        
        self.next_button = ttk.Button(self.nav_frame, text="Next Problem", command=self.next_problem)
        self.next_button.pack(side=tk.RIGHT)

    def next_problem(self):
        # Generate a new random problem
        new_problem = self.problem_bank.generate_problem()
        self.load_problem(new_problem['id'])
        # Since load_problem calls get_problem which we hacked to generate, 
        # we actually need to pass the problem object directly or update load_problem.
        # Let's update load_problem to accept an object or ID.
        
    def load_problem(self, problem_or_id):
        if isinstance(problem_or_id, dict):
            self.current_problem = problem_or_id
        else:
            # Fallback or initial load
            self.current_problem = self.problem_bank.generate_problem()
            
        if not self.current_problem:
            return

        # Update UI
        self.desc_label.config(text=f"Problem {self.current_problem['id']}: {self.current_problem['description']}")
        self.question_label.config(text=self.current_problem['question'])
        self.unit_label.config(text=self.current_problem['unit'])
        self.answer_var.set("")
        self.feedback_label.config(text="", foreground="black")
        
        # Draw Circuit
        self.circuit_view.draw_circuit(self.current_problem['circuit_def'])

    def check_answer(self):
        if not self.current_problem:
            return
            
        user_input = self.answer_var.get()
        try:
            user_val = float(user_input)
        except ValueError:
            self.feedback_label.config(text="Please enter a valid number.", foreground="red")
            return

        # Solve circuit to get correct answer
        try:
            solution = self.solver.solve_circuit(self.current_problem['circuit_def'])
        except Exception as e:
            self.feedback_label.config(text=f"Solver error: {e}", foreground="red")
            return

        target_var = self.current_problem['target_variable']
        
        if 'error' in solution:
            self.feedback_label.config(text=f"Error in solver: {solution['error']}", foreground="red")
            return
            
        correct_val = solution.get(target_var)
        
        if correct_val is None:
             self.feedback_label.config(text=f"Error: Target variable {target_var} not found in solution.", foreground="red")
             return

        # Check with tolerance
        if abs(user_val - correct_val) < 0.1:
            self.feedback_label.config(text="Correct! Great job.", foreground="green")
        else:
            self.feedback_label.config(text=f"Incorrect. Try again.", foreground="red")

    def next_problem(self):
        new_problem = self.problem_bank.generate_problem()
        self.load_problem(new_problem)
