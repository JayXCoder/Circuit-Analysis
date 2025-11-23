"""
Test script for Learning Modules
"""
from logic.learning_modules import get_all_modules

def test_modules():
    print("Testing Learning Modules...")
    modules = get_all_modules()
    
    print(f"\nAvailable modules: {len(modules)}")
    for key, module in modules.items():
        print(f"\n--- {module.name} ---")
        print(f"Description: {module.description}")
        print(f"Lessons: {len(module.lessons)}")
        
        for i, lesson in enumerate(module.lessons):
            print(f"\n  Lesson {i+1}: {lesson.title}")
            print(f"  Problems: {len(lesson.problems)}")
            
            # Test first problem
            if lesson.problems:
                problem = lesson.problems[0]
                print(f"  Sample problem: {problem['question']}")
                print(f"  Target: {problem['target_variable']}")
    
    print("\n✓ All modules loaded successfully!")

if __name__ == "__main__":
    test_modules()
