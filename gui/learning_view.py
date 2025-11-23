import tkinter as tk
from tkinter import ttk, messagebox
from logic.learning_modules import get_all_modules
from logic.circuit_solver import CircuitSolver
from gui.circuit_view import CircuitView

class LearningView(tk.Frame):
    def __init__(self, parent, on_back=None):
        super().__init__(parent)
        self.on_back = on_back
        self.solver = CircuitSolver()
        self.modules = get_all_modules()
        self.current_module = None
        self.current_problem_index = 0
        
        self.setup_ui()
        self.show_module_selection()

    def setup_ui(self):
        # Header
        header_frame = ttk.Frame(self)
        header_frame.pack(fill=tk.X, pady=10)
        
        if self.on_back:
            ttk.Button(header_frame, text="< Back", command=self.on_back).pack(side=tk.LEFT, padx=10)
            
        self.title_label = ttk.Label(header_frame, text="Learning Modules", font=("Helvetica", 16, "bold"))
        self.title_label.pack(side=tk.LEFT, padx=10)

        # Main content area (will be populated dynamically)
        self.content_frame = ttk.Frame(self)
        self.content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

    def show_module_selection(self):
        """Show module selection screen"""
        self.clear_content()
        self.title_label.config(text="Learning Modules - Select a Topic")
        
        ttk.Label(self.content_frame, text="Choose a circuit analysis technique to learn:", 
                 font=("Helvetica", 12)).pack(pady=20)
        
        for key, module in self.modules.items():
            btn = ttk.Button(
                self.content_frame, 
                text=f"{module.name}\n{module.description}",
                command=lambda m=module: self.start_module(m)
            )
            btn.pack(fill=tk.X, pady=10, ipady=15)

    def start_module(self, module):
        """Start a learning module"""
        self.current_module = module
        self.current_module.reset()
        self.show_lesson()

    def show_lesson(self):
        """Display current lesson"""
        self.clear_content()
        
        lesson = self.current_module.get_current_lesson()
        if not lesson:
            messagebox.showinfo("Complete", "You've completed all lessons in this module!")
            self.show_module_selection()
            return
        
        self.title_label.config(text=f"{self.current_module.name} - {lesson.title}")
        
        # Create scrollable frame for lesson content
        canvas = tk.Canvas(self.content_frame)
        scrollbar = ttk.Scrollbar(self.content_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Theory section
        theory_frame = ttk.LabelFrame(scrollable_frame, text="Theory", padding=10)
        theory_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        theory_text = tk.Text(theory_frame, wrap=tk.WORD, height=10, font=("Courier", 10))
        theory_text.insert(tk.END, lesson.theory)
        theory_text.config(state=tk.DISABLED)
        theory_text.pack(fill=tk.BOTH, expand=True)
        
        # Example section
        if lesson.example:
            example_frame = ttk.LabelFrame(scrollable_frame, text="Worked Example", padding=10)
            example_frame.pack(fill=tk.BOTH, expand=True, pady=10)
            
            if 'circuit_def' in lesson.example:
                # Draw circuit
                circuit_canvas = CircuitView(example_frame, width=500, height=250)
                circuit_canvas.draw_circuit(lesson.example['circuit_def'])
                circuit_canvas.pack(fill=tk.X, pady=5)
            
            if 'solution_steps' in lesson.example:
                steps_text = tk.Text(example_frame, wrap=tk.WORD, height=8, font=("Courier", 9))
                steps_text.insert(tk.END, "\n".join(lesson.example['solution_steps']))
                steps_text.config(state=tk.DISABLED)
                steps_text.pack(fill=tk.BOTH, expand=True)
        
        # Practice button
        practice_btn = ttk.Button(
            scrollable_frame,
            text="Start Practice Problems",
            command=self.show_practice
        )
        practice_btn.pack(pady=20)
        
        # Navigation buttons
        nav_frame = ttk.Frame(scrollable_frame)
        nav_frame.pack(fill=tk.X, pady=10)
        
        if self.current_module.current_lesson > 0:
            ttk.Button(nav_frame, text="< Previous Lesson", 
                      command=self.previous_lesson).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(nav_frame, text="Back to Modules", 
                  command=self.show_module_selection).pack(side=tk.LEFT, padx=5)
        
        if self.current_module.current_lesson < len(self.current_module.lessons) - 1:
            ttk.Button(nav_frame, text="Next Lesson >", 
                      command=self.next_lesson).pack(side=tk.RIGHT, padx=5)
        
        # Pack canvas and scrollbar
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def show_practice(self):
        """Show practice problems for current lesson"""
        self.clear_content()
        
        lesson = self.current_module.get_current_lesson()
        if not lesson or not lesson.problems:
            messagebox.showinfo("No Problems", "No practice problems available for this lesson.")
            return
        
        self.current_problem_index = 0
        self.display_problem()

    def display_problem(self):
        """Display a practice problem"""
        self.clear_content()
        
        lesson = self.current_module.get_current_lesson()
        if self.current_problem_index >= len(lesson.problems):
            messagebox.showinfo("Complete", "You've completed all practice problems!")
            self.show_lesson()
            return
        
        problem = lesson.problems[self.current_problem_index]
        
        self.title_label.config(text=f"Practice Problem {self.current_problem_index + 1}/{len(lesson.problems)}")
        
        # Problem description
        ttk.Label(self.content_frame, text=problem['description'], 
                 font=("Helvetica", 12, "bold")).pack(pady=10)
        
        # Circuit visualization
        if 'circuit_def' in problem:
            circuit_canvas = CircuitView(self.content_frame, width=500, height=250)
            circuit_canvas.draw_circuit(problem['circuit_def'])
            circuit_canvas.pack(fill=tk.X, pady=10)
        
        # Question
        ttk.Label(self.content_frame, text=problem['question'], 
                 font=("Helvetica", 11)).pack(pady=10)
        
        # Answer input
        answer_frame = ttk.Frame(self.content_frame)
        answer_frame.pack(pady=10)
        
        ttk.Label(answer_frame, text="Your Answer:").pack(side=tk.LEFT, padx=5)
        self.answer_var = tk.StringVar()
        answer_entry = ttk.Entry(answer_frame, textvariable=self.answer_var, width=15)
        answer_entry.pack(side=tk.LEFT, padx=5)
        ttk.Label(answer_frame, text=problem.get('unit', '')).pack(side=tk.LEFT, padx=5)
        
        # Feedback label
        self.feedback_label = ttk.Label(self.content_frame, text="", font=("Helvetica", 10))
        self.feedback_label.pack(pady=10)
        
        # Buttons
        btn_frame = ttk.Frame(self.content_frame)
        btn_frame.pack(pady=20)
        
        ttk.Button(btn_frame, text="Check Answer", 
                  command=lambda: self.check_answer(problem)).pack(side=tk.LEFT, padx=5)
        
        if 'hint' in problem:
            ttk.Button(btn_frame, text="Show Hint", 
                      command=lambda: messagebox.showinfo("Hint", problem['hint'])).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(btn_frame, text="Next Problem", 
                  command=self.next_problem).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(btn_frame, text="Back to Lesson", 
                  command=self.show_lesson).pack(side=tk.LEFT, padx=5)

    def check_answer(self, problem):
        """Check user's answer"""
        try:
            user_answer = float(self.answer_var.get())
        except ValueError:
            self.feedback_label.config(text="Please enter a valid number", foreground="red")
            return
        
        # Solve the circuit
        solution = self.solver.solve_circuit(problem['circuit_def'])
        
        if 'error' in solution:
            self.feedback_label.config(text=f"Error: {solution['error']}", foreground="red")
            return
        
        correct_answer = solution.get(problem['target_variable'])
        
        if correct_answer is None:
            self.feedback_label.config(text="Could not find solution", foreground="red")
            return
        
        # Check with tolerance
        if abs(user_answer - correct_answer) < 0.1:
            self.feedback_label.config(
                text=f"✓ Correct! The answer is {correct_answer:.2f} {problem.get('unit', '')}", 
                foreground="green"
            )
        else:
            self.feedback_label.config(
                text=f"✗ Incorrect. Try again! (Correct: {correct_answer:.2f})", 
                foreground="red"
            )

    def next_problem(self):
        """Move to next problem"""
        lesson = self.current_module.get_current_lesson()
        if self.current_problem_index < len(lesson.problems) - 1:
            self.current_problem_index += 1
            self.display_problem()
        else:
            messagebox.showinfo("Complete", "You've completed all problems!")
            self.show_lesson()

    def next_lesson(self):
        """Move to next lesson"""
        if self.current_module.next_lesson():
            self.show_lesson()

    def previous_lesson(self):
        """Move to previous lesson"""
        if self.current_module.previous_lesson():
            self.show_lesson()

    def clear_content(self):
        """Clear the content frame"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()
