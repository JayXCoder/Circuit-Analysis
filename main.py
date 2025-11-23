import tkinter as tk
from gui.main_menu import MainMenu

def main():
    root = tk.Tk()
    root.title("Virtual Tutor for DC Circuit Analysis")
    root.geometry("800x700")
    
    app = MainMenu(root)
    
    root.mainloop()

if __name__ == "__main__":
    main()
