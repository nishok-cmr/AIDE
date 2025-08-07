"""
AI Integration Module
Provides Gemini AI integration for code generation and assistance
"""

import os
import json
import requests
from typing import Optional, Dict, Any
import google.generativeai as genai
from dotenv import load_dotenv

class GeminiAI:
    def __init__(self):
        # Load environment variables
        load_dotenv()
        
        # Initialize Gemini API
        self.api_key = os.getenv("GEMINI_API_KEY")
        if self.api_key:
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel('gemini-pro')
        else:
            self.model = None
            print("Warning: GEMINI_API_KEY not found. AI features will be disabled.")
            
        # Default prompts
        self.prompts = {
            "code_generation": """
You are an expert programmer. Generate clean, well-documented code based on the following requirements:

Requirements: {prompt}

Please provide:
1. Complete, runnable code
2. Clear comments explaining the logic
3. Error handling where appropriate
4. Best practices and conventions

Language: {language}
""",
            "code_explanation": """
Please explain the following code in detail:

Code:
{code}

Please provide:
1. What the code does
2. How it works step by step
3. Key concepts and patterns used
4. Potential improvements or optimizations
""",
            "bug_fixing": """
Please analyze and fix any bugs in the following code:

Code:
{code}

Please provide:
1. Identified bugs and issues
2. Fixed code with explanations
3. Prevention strategies for similar bugs
4. Best practices to follow
""",
            "code_optimization": """
Please optimize the following code for better performance, readability, and maintainability:

Code:
{code}

Please provide:
1. Optimized code
2. Performance improvements made
3. Readability enhancements
4. Maintainability improvements
""",
            "add_comments": """
Please add comprehensive comments to the following code:

Code:
{code}

Please provide:
1. Code with detailed comments
2. Function and class documentation
3. Inline comments for complex logic
4. Usage examples where appropriate
"""
        }
        
    def generate_code(self, prompt: str, language: str = "python") -> str:
        """Generate code based on prompt"""
        if not self.model:
            return self._fallback_code_generation(prompt, language)
            
        try:
            formatted_prompt = self.prompts["code_generation"].format(
                prompt=prompt, language=language
            )
            
            response = self.model.generate_content(formatted_prompt)
            return response.text
        except Exception as e:
            print(f"Error generating code: {e}")
            return self._fallback_code_generation(prompt, language)
            
    def explain_code(self, code: str) -> str:
        """Explain the given code"""
        if not self.model:
            return self._fallback_code_explanation(code)
            
        try:
            formatted_prompt = self.prompts["code_explanation"].format(code=code)
            response = self.model.generate_content(formatted_prompt)
            return response.text
        except Exception as e:
            print(f"Error explaining code: {e}")
            return self._fallback_code_explanation(code)
            
    def fix_bugs(self, code: str) -> str:
        """Fix bugs in the given code"""
        if not self.model:
            return self._fallback_bug_fixing(code)
            
        try:
            formatted_prompt = self.prompts["bug_fixing"].format(code=code)
            response = self.model.generate_content(formatted_prompt)
            return response.text
        except Exception as e:
            print(f"Error fixing bugs: {e}")
            return self._fallback_bug_fixing(code)
            
    def optimize_code(self, code: str) -> str:
        """Optimize the given code"""
        if not self.model:
            return self._fallback_code_optimization(code)
            
        try:
            formatted_prompt = self.prompts["code_optimization"].format(code=code)
            response = self.model.generate_content(formatted_prompt)
            return response.text
        except Exception as e:
            print(f"Error optimizing code: {e}")
            return self._fallback_code_optimization(code)
            
    def add_comments(self, code: str) -> str:
        """Add comments to the given code"""
        if not self.model:
            return self._fallback_add_comments(code)
            
        try:
            formatted_prompt = self.prompts["add_comments"].format(code=code)
            response = self.model.generate_content(formatted_prompt)
            return response.text
        except Exception as e:
            print(f"Error adding comments: {e}")
            return self._fallback_add_comments(code)
            
    def _fallback_code_generation(self, prompt: str, language: str) -> str:
        """Fallback code generation when AI is not available"""
        if "calculator" in prompt.lower():
            return self._generate_calculator()
        elif "web" in prompt.lower() or "html" in prompt.lower():
            return self._generate_web_page()
        elif "data" in prompt.lower() or "analysis" in prompt.lower():
            return self._generate_data_analysis()
        else:
            return self._generate_basic_program()
            
    def _fallback_code_explanation(self, code: str) -> str:
        """Fallback code explanation"""
        return f"""
Code Analysis:

This code appears to be a {self._detect_language(code)} program.

Key observations:
- The code contains {len(code.split())} words
- It has {len(code.splitlines())} lines
- Contains functions, classes, or basic logic

For a detailed explanation, please ensure the Gemini API key is configured.
"""
        
    def _fallback_bug_fixing(self, code: str) -> str:
        """Fallback bug fixing"""
        return f"""
Bug Analysis:

Common issues to check:
1. Syntax errors
2. Indentation problems
3. Missing imports
4. Variable scope issues
5. Logic errors

Please review the code manually or configure the Gemini API key for AI-powered bug fixing.
"""
        
    def _fallback_code_optimization(self, code: str) -> str:
        """Fallback code optimization"""
        return f"""
Optimization Suggestions:

1. Check for redundant code
2. Optimize loops and data structures
3. Improve variable naming
4. Add error handling
5. Consider performance bottlenecks

For AI-powered optimization, please configure the Gemini API key.
"""
        
    def _fallback_add_comments(self, code: str) -> str:
        """Fallback comment addition"""
        return f"""
Comment Addition:

Please add comments manually or configure the Gemini API key for AI-powered comment generation.

Suggested comment types:
1. Function documentation
2. Inline comments for complex logic
3. Class and method descriptions
4. Usage examples
"""
        
    def _detect_language(self, code: str) -> str:
        """Detect programming language from code"""
        if "def " in code and "import " in code:
            return "Python"
        elif "function " in code or "var " in code:
            return "JavaScript"
        elif "<html" in code or "<div" in code:
            return "HTML"
        elif "{" in code and ":" in code and ";" in code:
            return "CSS"
        else:
            return "programming"
            
    def _generate_calculator(self) -> str:
        """Generate a simple calculator"""
        return '''import tkinter as tk
from tkinter import ttk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        
        # Display
        self.display = tk.Entry(root, width=30, font=("Arial", 16))
        self.display.grid(row=0, column=0, columnspan=4, padx=5, pady=5)
        
        # Buttons
        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            '0', '.', '=', '+'
        ]
        
        row = 1
        col = 0
        for button in buttons:
            cmd = lambda x=button: self.click(x)
            tk.Button(root, text=button, width=7, height=2, command=cmd).grid(row=row, column=col)
            col += 1
            if col > 3:
                col = 0
                row += 1
                
        # Clear button
        tk.Button(root, text='C', width=7, height=2, command=self.clear).grid(row=row, column=col)
        
    def click(self, key):
        if key == '=':
            try:
                result = eval(self.display.get())
                self.display.delete(0, tk.END)
                self.display.insert(tk.END, str(result))
            except:
                self.display.delete(0, tk.END)
                self.display.insert(tk.END, "Error")
        else:
            self.display.insert(tk.END, key)
            
    def clear(self):
        self.display.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()'''
        
    def _generate_web_page(self) -> str:
        """Generate a simple web page"""
        return '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>My Website</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 0;
            padding: 20px;
            background-color: #f0f0f0;
        }
        .container {
            max-width: 800px;
            margin: 0 auto;
            background-color: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        h1 {
            color: #333;
            text-align: center;
        }
        .content {
            line-height: 1.6;
        }
        .button {
            background-color: #007bff;
            color: white;
            padding: 10px 20px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-size: 16px;
        }
        .button:hover {
            background-color: #0056b3;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Welcome to My Website</h1>
        <div class="content">
            <p>This is a simple web page created with HTML and CSS.</p>
            <p>You can customize this page by:</p>
            <ul>
                <li>Adding more content</li>
                <li>Changing colors and styles</li>
                <li>Adding images and links</li>
                <li>Including JavaScript for interactivity</li>
            </ul>
            <button class="button" onclick="alert('Hello!')">Click Me</button>
        </div>
    </div>
</body>
</html>'''
        
    def _generate_data_analysis(self) -> str:
        """Generate a data analysis script"""
        return '''import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Sample data analysis script
def analyze_data():
    # Create sample data
    data = {
        'Name': ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve'],
        'Age': [25, 30, 35, 28, 32],
        'Salary': [50000, 60000, 75000, 55000, 70000],
        'Department': ['IT', 'HR', 'IT', 'Marketing', 'IT']
    }
    
    # Create DataFrame
    df = pd.DataFrame(data)
    
    # Basic statistics
    print("Data Overview:")
    print(df.describe())
    print("\\nDepartment Distribution:")
    print(df['Department'].value_counts())
    
    # Visualizations
    plt.figure(figsize=(12, 4))
    
    # Age distribution
    plt.subplot(1, 3, 1)
    plt.hist(df['Age'], bins=5, color='skyblue', edgecolor='black')
    plt.title('Age Distribution')
    plt.xlabel('Age')
    plt.ylabel('Frequency')
    
    # Salary by department
    plt.subplot(1, 3, 2)
    df.groupby('Department')['Salary'].mean().plot(kind='bar', color='lightgreen')
    plt.title('Average Salary by Department')
    plt.xlabel('Department')
    plt.ylabel('Average Salary')
    plt.xticks(rotation=45)
    
    # Age vs Salary scatter
    plt.subplot(1, 3, 3)
    plt.scatter(df['Age'], df['Salary'], color='red', alpha=0.7)
    plt.title('Age vs Salary')
    plt.xlabel('Age')
    plt.ylabel('Salary')
    
    plt.tight_layout()
    plt.show()
    
    # Additional analysis
    print("\\nCorrelation between Age and Salary:")
    correlation = df['Age'].corr(df['Salary'])
    print(f"Correlation coefficient: {correlation:.3f}")
    
    return df

if __name__ == "__main__":
    df = analyze_data()'''
        
    def _generate_basic_program(self) -> str:
        """Generate a basic program"""
        return '''def main():
    """
    Main function - entry point of the program
    """
    print("Hello, World!")
    
    # Get user input
    name = input("Enter your name: ")
    print(f"Nice to meet you, {name}!")
    
    # Simple calculation
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        
        print(f"Sum: {num1 + num2}")
        print(f"Difference: {num1 - num2}")
        print(f"Product: {num1 * num2}")
        
        if num2 != 0:
            print(f"Quotient: {num1 / num2}")
        else:
            print("Cannot divide by zero!")
            
    except ValueError:
        print("Please enter valid numbers!")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()'''
        
    def is_available(self) -> bool:
        """Check if AI is available"""
        return self.model is not None
        
    def get_api_status(self) -> Dict[str, Any]:
        """Get API status information"""
        return {
            "available": self.is_available(),
            "api_key_configured": bool(self.api_key),
            "model": "gemini-pro" if self.model else None
        } 