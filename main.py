#!/usr/bin/env python3
"""
Code Editor IDE with Gemini AI Integration
A modern code editor with AI-powered features
"""

import sys
import os
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading
import json
import webbrowser
from datetime import datetime
import traceback

# Add the src directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.editor import CodeEditor
from src.ai_integration import GeminiAI
from src.file_manager import FileManager
from src.settings import Settings
from src.theme_manager import ThemeManager
from src.project_manager import ProjectManager
from src.debugger import Debugger
from src.terminal import Terminal
from src.extensions import ExtensionManager

class CodeEditorIDE:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Code Editor IDE - Powered by Gemini AI")
        self.root.geometry("1400x900")
        self.root.minsize(800, 600)
        
        # Initialize components
        self.settings = Settings()
        self.theme_manager = ThemeManager()
        self.file_manager = FileManager()
        self.ai_integration = GeminiAI()
        self.project_manager = ProjectManager()
        self.debugger = Debugger()
        self.terminal = Terminal()
        self.extension_manager = ExtensionManager()
        
        # Setup UI
        self.setup_ui()
        self.setup_menu()
        self.setup_status_bar()
        self.setup_shortcuts()
        
        # Load settings
        self.load_settings()
        
        # Start file watcher
        self.start_file_watcher()
        
    def setup_ui(self):
        """Setup the main UI components"""
        # Create main container
        self.main_container = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        self.main_container.pack(fill=tk.BOTH, expand=True)
        
        # Create sidebar
        self.setup_sidebar()
        
        # Create main editor area
        self.setup_editor_area()
        
        # Create bottom panel
        self.setup_bottom_panel()
        
    def setup_sidebar(self):
        """Setup the sidebar with file explorer and AI panel"""
        self.sidebar = ttk.Frame(self.main_container)
        self.main_container.add(self.sidebar, weight=1)
        
        # File explorer
        self.file_explorer = ttk.Treeview(self.sidebar, show="tree")
        self.file_explorer.pack(fill=tk.BOTH, expand=True, pady=(5, 0))
        
        # AI Panel
        self.ai_panel = ttk.Frame(self.sidebar)
        self.ai_panel.pack(fill=tk.X, pady=5)
        
        # AI Input
        self.ai_input = tk.Text(self.ai_panel, height=4, wrap=tk.WORD)
        self.ai_input.pack(fill=tk.X, padx=5, pady=2)
        
        # AI Buttons
        ai_buttons_frame = ttk.Frame(self.ai_panel)
        ai_buttons_frame.pack(fill=tk.X, padx=5, pady=2)
        
        ttk.Button(ai_buttons_frame, text="Generate Code", 
                  command=self.generate_code).pack(side=tk.LEFT, padx=2)
        ttk.Button(ai_buttons_frame, text="Explain Code", 
                  command=self.explain_code).pack(side=tk.LEFT, padx=2)
        ttk.Button(ai_buttons_frame, text="Fix Bugs", 
                  command=self.fix_bugs).pack(side=tk.LEFT, padx=2)
        
    def setup_editor_area(self):
        """Setup the main editor area"""
        self.editor_container = ttk.Frame(self.main_container)
        self.main_container.add(self.editor_container, weight=3)
        
        # Create notebook for multiple tabs
        self.notebook = ttk.Notebook(self.editor_container)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Bind tab events
        self.notebook.bind("<<NotebookTabChanged>>", self.on_tab_changed)
        
        # Create welcome tab
        self.create_welcome_tab()
        
    def setup_bottom_panel(self):
        """Setup the bottom panel with terminal and output"""
        self.bottom_panel = ttk.PanedWindow(self.root, orient=tk.VERTICAL)
        self.bottom_panel.pack(fill=tk.X, side=tk.BOTTOM)
        
        # Terminal
        self.terminal_frame = ttk.Frame(self.bottom_panel)
        self.bottom_panel.add(self.terminal_frame, weight=1)
        
        # Output panel
        self.output_frame = ttk.Frame(self.bottom_panel)
        self.bottom_panel.add(self.output_frame, weight=1)
        
        # Setup terminal
        self.terminal.setup_ui(self.terminal_frame)
        
        # Setup output
        self.setup_output_panel()
        
    def setup_output_panel(self):
        """Setup the output panel"""
        # Output notebook
        self.output_notebook = ttk.Notebook(self.output_frame)
        self.output_notebook.pack(fill=tk.BOTH, expand=True)
        
        # Problems tab
        self.problems_frame = ttk.Frame(self.output_notebook)
        self.output_notebook.add(self.problems_frame, text="Problems")
        
        self.problems_tree = ttk.Treeview(self.problems_frame, columns=("line", "message"), show="tree headings")
        self.problems_tree.heading("line", text="Line")
        self.problems_tree.heading("message", text="Message")
        self.problems_tree.pack(fill=tk.BOTH, expand=True)
        
        # Output tab
        self.output_text = tk.Text(self.output_notebook, height=6)
        self.output_notebook.add(self.output_text, text="Output")
        
    def setup_menu(self):
        """Setup the menu bar"""
        self.menubar = tk.Menu(self.root)
        self.root.config(menu=self.menubar)
        
        # File menu
        file_menu = tk.Menu(self.menubar, tearoff=0)
        self.menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="New File", command=self.new_file, accelerator="Ctrl+N")
        file_menu.add_command(label="Open File", command=self.open_file, accelerator="Ctrl+O")
        file_menu.add_command(label="Save", command=self.save_file, accelerator="Ctrl+S")
        file_menu.add_command(label="Save As", command=self.save_file_as, accelerator="Ctrl+Shift+S")
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.quit_app)
        
        # Edit menu
        edit_menu = tk.Menu(self.menubar, tearoff=0)
        self.menubar.add_cascade(label="Edit", menu=edit_menu)
        edit_menu.add_command(label="Undo", command=self.undo, accelerator="Ctrl+Z")
        edit_menu.add_command(label="Redo", command=self.redo, accelerator="Ctrl+Y")
        edit_menu.add_separator()
        edit_menu.add_command(label="Cut", command=self.cut, accelerator="Ctrl+X")
        edit_menu.add_command(label="Copy", command=self.copy, accelerator="Ctrl+C")
        edit_menu.add_command(label="Paste", command=self.paste, accelerator="Ctrl+V")
        edit_menu.add_separator()
        edit_menu.add_command(label="Find", command=self.find_text, accelerator="Ctrl+F")
        edit_menu.add_command(label="Replace", command=self.replace_text, accelerator="Ctrl+H")
        
        # View menu
        view_menu = tk.Menu(self.menubar, tearoff=0)
        self.menubar.add_cascade(label="View", menu=view_menu)
        view_menu.add_command(label="Toggle Sidebar", command=self.toggle_sidebar)
        view_menu.add_command(label="Toggle Terminal", command=self.toggle_terminal)
        view_menu.add_separator()
        view_menu.add_command(label="Zoom In", command=self.zoom_in, accelerator="Ctrl+=")
        view_menu.add_command(label="Zoom Out", command=self.zoom_out, accelerator="Ctrl+-")
        view_menu.add_command(label="Reset Zoom", command=self.reset_zoom, accelerator="Ctrl+0")
        
        # AI menu
        ai_menu = tk.Menu(self.menubar, tearoff=0)
        self.menubar.add_cascade(label="AI", menu=ai_menu)
        ai_menu.add_command(label="Generate Code", command=self.generate_code)
        ai_menu.add_command(label="Explain Code", command=self.explain_code)
        ai_menu.add_command(label="Fix Bugs", command=self.fix_bugs)
        ai_menu.add_command(label="Optimize Code", command=self.optimize_code)
        ai_menu.add_command(label="Add Comments", command=self.add_comments)
        ai_menu.add_separator()
        ai_menu.add_command(label="AI Settings", command=self.ai_settings)
        
        # Run menu
        run_menu = tk.Menu(self.menubar, tearoff=0)
        self.menubar.add_cascade(label="Run", menu=run_menu)
        run_menu.add_command(label="Run File", command=self.run_file, accelerator="F5")
        run_menu.add_command(label="Debug File", command=self.debug_file, accelerator="F6")
        run_menu.add_separator()
        run_menu.add_command(label="Stop", command=self.stop_execution, accelerator="Shift+F5")
        
        # Tools menu
        tools_menu = tk.Menu(self.menubar, tearoff=0)
        self.menubar.add_cascade(label="Tools", menu=tools_menu)
        tools_menu.add_command(label="Format Code", command=self.format_code)
        tools_menu.add_command(label="Lint Code", command=self.lint_code)
        tools_menu.add_separator()
        tools_menu.add_command(label="Extensions", command=self.show_extensions)
        tools_menu.add_command(label="Settings", command=self.show_settings)
        
        # Help menu
        help_menu = tk.Menu(self.menubar, tearoff=0)
        self.menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="Documentation", command=self.show_documentation)
        help_menu.add_command(label="About", command=self.show_about)
        
    def setup_status_bar(self):
        """Setup the status bar"""
        self.status_bar = ttk.Frame(self.root)
        self.status_bar.pack(fill=tk.X, side=tk.BOTTOM)
        
        # Status labels
        self.status_label = ttk.Label(self.status_bar, text="Ready")
        self.status_label.pack(side=tk.LEFT, padx=5)
        
        self.position_label = ttk.Label(self.status_bar, text="Line 1, Column 1")
        self.position_label.pack(side=tk.RIGHT, padx=5)
        
    def setup_shortcuts(self):
        """Setup keyboard shortcuts"""
        self.root.bind("<Control-n>", lambda e: self.new_file())
        self.root.bind("<Control-o>", lambda e: self.open_file())
        self.root.bind("<Control-s>", lambda e: self.save_file())
        self.root.bind("<Control-Shift-S>", lambda e: self.save_file_as())
        self.root.bind("<F5>", lambda e: self.run_file())
        self.root.bind("<F6>", lambda e: self.debug_file())
        self.root.bind("<Control-Key-0>", lambda e: self.reset_zoom())
        self.root.bind("<Control-Key-equal>", lambda e: self.zoom_in())
        self.root.bind("<Control-Key-minus>", lambda e: self.zoom_out())
        
    def create_welcome_tab(self):
        """Create a welcome tab"""
        welcome_frame = ttk.Frame(self.notebook)
        self.notebook.add(welcome_frame, text="Welcome")
        
        welcome_text = tk.Text(welcome_frame, wrap=tk.WORD, padx=20, pady=20)
        welcome_text.pack(fill=tk.BOTH, expand=True)
        
        welcome_content = """
Welcome to Code Editor IDE!

Features:
• Modern code editing with syntax highlighting
• AI-powered code generation and assistance
• Integrated terminal and debugging
• File explorer and project management
• Extensions and customization
• Multiple themes and settings

Getting Started:
1. Open a file or create a new one
2. Use the AI panel to generate code
3. Run your code with F5
4. Customize settings as needed

Keyboard Shortcuts:
• Ctrl+N: New file
• Ctrl+O: Open file
• Ctrl+S: Save file
• F5: Run file
• Ctrl+F: Find text
• Ctrl+H: Replace text

AI Features:
• Generate code from descriptions
• Explain existing code
• Fix bugs automatically
• Optimize code performance
• Add comments and documentation
        """
        
        welcome_text.insert(tk.END, welcome_content)
        welcome_text.config(state=tk.DISABLED)
        
    def new_file(self):
        """Create a new file tab"""
        editor = CodeEditor(self.notebook)
        self.notebook.add(editor, text="Untitled")
        self.notebook.select(editor)
        
    def open_file(self):
        """Open a file"""
        file_path = filedialog.askopenfilename(
            title="Open File",
            filetypes=[
                ("All Files", "*.*"),
                ("Python Files", "*.py"),
                ("JavaScript Files", "*.js"),
                ("HTML Files", "*.html"),
                ("CSS Files", "*.css"),
                ("JSON Files", "*.json"),
                ("Text Files", "*.txt")
            ]
        )
        
        if file_path:
            self.open_file_in_editor(file_path)
            
    def open_file_in_editor(self, file_path):
        """Open a file in the editor"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                content = file.read()
                
            editor = CodeEditor(self.notebook)
            editor.insert(tk.END, content)
            editor.file_path = file_path
            
            # Set tab title
            filename = os.path.basename(file_path)
            self.notebook.tab(editor, text=filename)
            self.notebook.select(editor)
            
            self.status_label.config(text=f"Opened: {file_path}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Could not open file: {str(e)}")
            
    def save_file(self):
        """Save the current file"""
        current_editor = self.get_current_editor()
        if not current_editor:
            return
            
        if hasattr(current_editor, 'file_path') and current_editor.file_path:
            self.save_editor_content(current_editor, current_editor.file_path)
        else:
            self.save_file_as()
            
    def save_file_as(self):
        """Save file as"""
        current_editor = self.get_current_editor()
        if not current_editor:
            return
            
        file_path = filedialog.asksaveasfilename(
            title="Save As",
            defaultextension=".py",
            filetypes=[
                ("Python Files", "*.py"),
                ("JavaScript Files", "*.js"),
                ("HTML Files", "*.html"),
                ("CSS Files", "*.css"),
                ("JSON Files", "*.json"),
                ("Text Files", "*.txt"),
                ("All Files", "*.*")
            ]
        )
        
        if file_path:
            self.save_editor_content(current_editor, file_path)
            current_editor.file_path = file_path
            filename = os.path.basename(file_path)
            self.notebook.tab(current_editor, text=filename)
            
    def save_editor_content(self, editor, file_path):
        """Save editor content to file"""
        try:
            content = editor.get(1.0, tk.END)
            with open(file_path, 'w', encoding='utf-8') as file:
                file.write(content)
            self.status_label.config(text=f"Saved: {file_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Could not save file: {str(e)}")
            
    def get_current_editor(self):
        """Get the current active editor"""
        current_tab = self.notebook.select()
        if current_tab:
            return self.notebook.children[current_tab.split('.')[-1]]
        return None
        
    def on_tab_changed(self, event):
        """Handle tab change events"""
        current_editor = self.get_current_editor()
        if current_editor and hasattr(current_editor, 'file_path'):
            self.status_label.config(text=f"Current: {current_editor.file_path}")
        else:
            self.status_label.config(text="Ready")
            
    def generate_code(self):
        """Generate code using AI"""
        prompt = self.ai_input.get(1.0, tk.END).strip()
        if not prompt:
            messagebox.showwarning("Warning", "Please enter a prompt for code generation")
            return
            
        current_editor = self.get_current_editor()
        if not current_editor:
            self.new_file()
            current_editor = self.get_current_editor()
            
        def generate():
            try:
                self.status_label.config(text="Generating code...")
                generated_code = self.ai_integration.generate_code(prompt)
                current_editor.delete(1.0, tk.END)
                current_editor.insert(1.0, generated_code)
                self.status_label.config(text="Code generated successfully")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to generate code: {str(e)}")
                self.status_label.config(text="Code generation failed")
                
        threading.Thread(target=generate, daemon=True).start()
        
    def explain_code(self):
        """Explain the current code using AI"""
        current_editor = self.get_current_editor()
        if not current_editor:
            messagebox.showwarning("Warning", "No code to explain")
            return
            
        code = current_editor.get(1.0, tk.END).strip()
        if not code:
            messagebox.showwarning("Warning", "No code to explain")
            return
            
        def explain():
            try:
                self.status_label.config(text="Explaining code...")
                explanation = self.ai_integration.explain_code(code)
                self.show_ai_output("Code Explanation", explanation)
                self.status_label.config(text="Code explained")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to explain code: {str(e)}")
                self.status_label.config(text="Code explanation failed")
                
        threading.Thread(target=explain, daemon=True).start()
        
    def fix_bugs(self):
        """Fix bugs in the current code using AI"""
        current_editor = self.get_current_editor()
        if not current_editor:
            messagebox.showwarning("Warning", "No code to fix")
            return
            
        code = current_editor.get(1.0, tk.END).strip()
        if not code:
            messagebox.showwarning("Warning", "No code to fix")
            return
            
        def fix():
            try:
                self.status_label.config(text="Fixing bugs...")
                fixed_code = self.ai_integration.fix_bugs(code)
                current_editor.delete(1.0, tk.END)
                current_editor.insert(1.0, fixed_code)
                self.status_label.config(text="Bugs fixed")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to fix bugs: {str(e)}")
                self.status_label.config(text="Bug fixing failed")
                
        threading.Thread(target=fix, daemon=True).start()
        
    def optimize_code(self):
        """Optimize the current code using AI"""
        current_editor = self.get_current_editor()
        if not current_editor:
            messagebox.showwarning("Warning", "No code to optimize")
            return
            
        code = current_editor.get(1.0, tk.END).strip()
        if not code:
            messagebox.showwarning("Warning", "No code to optimize")
            return
            
        def optimize():
            try:
                self.status_label.config(text="Optimizing code...")
                optimized_code = self.ai_integration.optimize_code(code)
                current_editor.delete(1.0, tk.END)
                current_editor.insert(1.0, optimized_code)
                self.status_label.config(text="Code optimized")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to optimize code: {str(e)}")
                self.status_label.config(text="Code optimization failed")
                
        threading.Thread(target=optimize, daemon=True).start()
        
    def add_comments(self):
        """Add comments to the current code using AI"""
        current_editor = self.get_current_editor()
        if not current_editor:
            messagebox.showwarning("Warning", "No code to comment")
            return
            
        code = current_editor.get(1.0, tk.END).strip()
        if not code:
            messagebox.showwarning("Warning", "No code to comment")
            return
            
        def comment():
            try:
                self.status_label.config(text="Adding comments...")
                commented_code = self.ai_integration.add_comments(code)
                current_editor.delete(1.0, tk.END)
                current_editor.insert(1.0, commented_code)
                self.status_label.config(text="Comments added")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to add comments: {str(e)}")
                self.status_label.config(text="Comment addition failed")
                
        threading.Thread(target=comment, daemon=True).start()
        
    def show_ai_output(self, title, content):
        """Show AI output in a new window"""
        window = tk.Toplevel(self.root)
        window.title(title)
        window.geometry("600x400")
        
        text_widget = tk.Text(window, wrap=tk.WORD, padx=10, pady=10)
        text_widget.pack(fill=tk.BOTH, expand=True)
        
        text_widget.insert(tk.END, content)
        text_widget.config(state=tk.DISABLED)
        
    def run_file(self):
        """Run the current file"""
        current_editor = self.get_current_editor()
        if not current_editor:
            messagebox.showwarning("Warning", "No file to run")
            return
            
        if hasattr(current_editor, 'file_path') and current_editor.file_path:
            self.terminal.run_file(current_editor.file_path)
        else:
            # Save temporary file and run
            temp_file = self.save_temp_file(current_editor)
            if temp_file:
                self.terminal.run_file(temp_file)
                
    def debug_file(self):
        """Debug the current file"""
        current_editor = self.get_current_editor()
        if not current_editor:
            messagebox.showwarning("Warning", "No file to debug")
            return
            
        if hasattr(current_editor, 'file_path') and current_editor.file_path:
            self.debugger.start_debugging(current_editor.file_path)
        else:
            temp_file = self.save_temp_file(current_editor)
            if temp_file:
                self.debugger.start_debugging(temp_file)
                
    def save_temp_file(self, editor):
        """Save editor content to a temporary file"""
        try:
            import tempfile
            content = editor.get(1.0, tk.END)
            temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False)
            temp_file.write(content)
            temp_file.close()
            return temp_file.name
        except Exception as e:
            messagebox.showerror("Error", f"Could not create temporary file: {str(e)}")
            return None
            
    def stop_execution(self):
        """Stop current execution"""
        self.terminal.stop_execution()
        self.debugger.stop_debugging()
        
    def format_code(self):
        """Format the current code"""
        current_editor = self.get_current_editor()
        if not current_editor:
            return
            
        try:
            import autopep8
            code = current_editor.get(1.0, tk.END)
            formatted_code = autopep8.fix_code(code)
            current_editor.delete(1.0, tk.END)
            current_editor.insert(1.0, formatted_code)
            self.status_label.config(text="Code formatted")
        except ImportError:
            messagebox.showwarning("Warning", "autopep8 not installed. Install it to format Python code.")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to format code: {str(e)}")
            
    def lint_code(self):
        """Lint the current code"""
        current_editor = self.get_current_editor()
        if not current_editor:
            return
            
        try:
            import py_compile
            code = current_editor.get(1.0, tk.END)
            py_compile.compile_string(code)
            self.status_label.config(text="Code linted successfully")
        except Exception as e:
            messagebox.showerror("Error", f"Linting failed: {str(e)}")
            
    def undo(self):
        """Undo last action"""
        current_editor = self.get_current_editor()
        if current_editor:
            current_editor.event_generate("<<Undo>>")
            
    def redo(self):
        """Redo last action"""
        current_editor = self.get_current_editor()
        if current_editor:
            current_editor.event_generate("<<Redo>>")
            
    def cut(self):
        """Cut selected text"""
        current_editor = self.get_current_editor()
        if current_editor:
            current_editor.event_generate("<<Cut>>")
            
    def copy(self):
        """Copy selected text"""
        current_editor = self.get_current_editor()
        if current_editor:
            current_editor.event_generate("<<Copy>>")
            
    def paste(self):
        """Paste text"""
        current_editor = self.get_current_editor()
        if current_editor:
            current_editor.event_generate("<<Paste>>")
            
    def find_text(self):
        """Open find dialog"""
        # Implementation for find dialog
        pass
        
    def replace_text(self):
        """Open replace dialog"""
        # Implementation for replace dialog
        pass
        
    def toggle_sidebar(self):
        """Toggle sidebar visibility"""
        if self.sidebar.winfo_viewable():
            self.sidebar.pack_forget()
        else:
            self.sidebar.pack(fill=tk.BOTH, side=tk.LEFT, before=self.editor_container)
            
    def toggle_terminal(self):
        """Toggle terminal visibility"""
        if self.bottom_panel.winfo_viewable():
            self.bottom_panel.pack_forget()
        else:
            self.bottom_panel.pack(fill=tk.X, side=tk.BOTTOM)
            
    def zoom_in(self):
        """Zoom in"""
        current_editor = self.get_current_editor()
        if current_editor:
            current_font = current_editor.cget("font")
            if current_font:
                size = int(current_font.split()[-1])
                current_editor.configure(font=(current_font.split()[0], size + 1))
                
    def zoom_out(self):
        """Zoom out"""
        current_editor = self.get_current_editor()
        if current_editor:
            current_font = current_editor.cget("font")
            if current_font:
                size = int(current_font.split()[-1])
                if size > 8:
                    current_editor.configure(font=(current_font.split()[0], size - 1))
                    
    def reset_zoom(self):
        """Reset zoom to default"""
        current_editor = self.get_current_editor()
        if current_editor:
            current_editor.configure(font=("Consolas", 10))
            
    def ai_settings(self):
        """Open AI settings dialog"""
        # Implementation for AI settings
        pass
        
    def show_extensions(self):
        """Show extensions dialog"""
        # Implementation for extensions dialog
        pass
        
    def show_settings(self):
        """Show settings dialog"""
        # Implementation for settings dialog
        pass
        
    def show_documentation(self):
        """Show documentation"""
        webbrowser.open("https://github.com/your-repo/code-editor-ide")
        
    def show_about(self):
        """Show about dialog"""
        about_text = """
Code Editor IDE v1.0

A modern code editor with AI integration powered by Gemini.

Features:
• Syntax highlighting
• AI-powered code generation
• Integrated terminal
• Debugging support
• File explorer
• Multiple themes
• Extensions support

Built with Python and Tkinter
AI powered by Google Gemini
        """
        messagebox.showinfo("About", about_text)
        
    def load_settings(self):
        """Load application settings"""
        try:
            self.settings.load()
            self.theme_manager.apply_theme(self.settings.get("theme", "default"))
        except Exception as e:
            print(f"Failed to load settings: {e}")
            
    def start_file_watcher(self):
        """Start file watching for auto-save"""
        # Implementation for file watching
        pass
        
    def quit_app(self):
        """Quit the application"""
        if messagebox.askokcancel("Quit", "Are you sure you want to quit?"):
            self.root.quit()
            
    def run(self):
        """Run the application"""
        try:
            self.root.mainloop()
        except KeyboardInterrupt:
            print("\nApplication interrupted by user")
        except Exception as e:
            print(f"Application error: {e}")
            traceback.print_exc()

if __name__ == "__main__":
    app = CodeEditorIDE()
    app.run() 