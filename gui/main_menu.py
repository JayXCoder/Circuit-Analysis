import tkinter as tk
from tkinter import ttk, messagebox
from gui.app_window import TutorApp
from gui.builder_view import BuilderView
from gui.learning_view import LearningView
from gui.visual_builder import VisualBuilderView

class MainMenu:
    def __init__(self, root):
        self.root = root
        self.root.title("Virtual Tutor - Main Menu")
        self.setup_ui()

    def setup_ui(self):
        self.frame = ttk.Frame(self.root, padding="20")
        self.frame.pack(fill=tk.BOTH, expand=True)

        # Title
        title = ttk.Label(self.frame, text="DC Circuit Analysis Tutor", font=("Helvetica", 20, "bold"))
        title.pack(pady=30)

        # Buttons
        tutor_btn = ttk.Button(self.frame, text="Tutor Mode (Random Practice)", command=self.start_tutor_mode)
        tutor_btn.pack(fill=tk.X, pady=10, ipady=10)

        learning_btn = ttk.Button(self.frame, text="Learning Modules (Guided Lessons)", command=self.start_learning_mode)
        learning_btn.pack(fill=tk.X, pady=10, ipady=10)

        visual_btn = ttk.Button(self.frame, text="Visual Circuit Builder (Drag & Drop)", command=self.start_visual_builder)
        visual_btn.pack(fill=tk.X, pady=10, ipady=10)

        helper_btn = ttk.Button(self.frame, text="Helper Mode (Simple Builder)", command=self.start_helper_mode)
        helper_btn.pack(fill=tk.X, pady=10, ipady=10)
        
        exit_btn = ttk.Button(self.frame, text="Exit", command=self.root.quit)
        exit_btn.pack(fill=tk.X, pady=20)

    def start_tutor_mode(self):
        # Clear current frame
        self.frame.destroy()
        # Start Tutor App
        self.app = TutorApp(self.root, on_back=self.return_to_menu)

    def start_learning_mode(self):
        # Clear current frame
        self.frame.destroy()
        # Start Learning View
        self.app = LearningView(self.root, on_back=self.return_to_menu)
        self.app.pack(fill=tk.BOTH, expand=True)

    def start_visual_builder(self):
        # Clear current frame
        self.frame.destroy()
        # Start Visual Builder
        self.app = VisualBuilderView(self.root, on_back=self.return_to_menu)
        self.app.pack(fill=tk.BOTH, expand=True)

    def start_helper_mode(self):
        # Clear current frame
        self.frame.destroy()
        # Start Builder View
        self.app = BuilderView(self.root, on_back=self.return_to_menu)
        self.app.pack(fill=tk.BOTH, expand=True)

    def return_to_menu(self):
        # This assumes TutorApp has a way to destroy itself or we pass a callback
        # For now, we will rebuild MainMenu
        # In a real app, we might use a Controller to switch frames
        for widget in self.root.winfo_children():
            widget.destroy()
        self.__init__(self.root)
