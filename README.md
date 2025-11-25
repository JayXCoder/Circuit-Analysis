# Circuit-Analysis

![Python](https://img.shields.io/badge/-Python-blue?logo=python&logoColor=white)

## 📝 Description

Analyze electrical circuits with ease using Circuit-Analysis, a Python-powered tool designed for both students and professionals. This application provides a platform to input circuit parameters and obtain detailed analysis, fostering a deeper understanding of circuit behavior. While the initial release focuses on core functionalities, future iterations will expand to incorporate more advanced features and analysis methods.

## 🛠️ Tech Stack

- 🐍 Python


## 📦 Key Dependencies

```
sympy: latest
numpy: latest
pillow: latest
PySpice: latest
```

## 📁 Project Structure

```
.
├── gui
│   ├── __init__.py
│   ├── app_window.py
│   ├── builder_view.py
│   ├── circuit_view.py
│   ├── components.py
│   ├── learning_view.py
│   ├── main_menu.py
│   └── visual_builder.py
├── logic
│   ├── __init__.py
│   ├── circuit_solver.py
│   ├── learning_modules.py
│   ├── problem_bank.py
│   └── spice_validator.py
├── main.py
├── requirements.txt
├── test_builder.py
├── test_learning.py
├── test_solver.py
└── test_spice.py
```

## 🛠️ Development Setup

### Python Setup
1. Install Python (v3.8+ recommended)
2. Create a virtual environment: `python -m venv venv`
3. Activate the environment:
   - Windows: `venv\Scripts\activate`
   - Unix/MacOS: `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`


## 👥 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork** the repository
2. **Clone** your fork: `git clone https://github.com/JayXCoder/Circuit-Analysis.git`
3. **Create** a new branch: `git checkout -b feature/your-feature`
4. **Commit** your changes: `git commit -am 'Add some feature'`
5. **Push** to your branch: `git push origin feature/your-feature`
6. **Open** a pull request

Please ensure your code follows the project's style guidelines and includes tests where applicable.