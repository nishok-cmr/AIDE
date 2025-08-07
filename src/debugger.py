"""
Debugger Module
Provides debugging functionality for code execution
"""

import sys
import traceback
import threading
from typing import Dict, List, Any, Optional
import tkinter as tk
from tkinter import ttk, messagebox

class Debugger:
    def __init__(self):
        self.is_debugging = False
        self.breakpoints = set()
        self.current_line = 0
        self.variables = {}
        self.call_stack = []
        self.debug_output = []
        
    def start_debugging(self, file_path: str):
        """Start debugging a file"""
        try:
            self.is_debugging = True
            self.debug_output = []
            self.variables = {}
            self.call_stack = []
            
            # Load and execute file with debugging
            with open(file_path, 'r') as f:
                code = f.read()
                
            self.debug_code(code, file_path)
            
        except Exception as e:
            messagebox.showerror("Debug Error", f"Error starting debugger: {e}")
            self.is_debugging = False
            
    def debug_code(self, code: str, file_path: str):
        """Debug the given code"""
        try:
            # Create a custom execution environment
            local_vars = {}
            global_vars = {}
            
            # Add debugging hooks
            def debug_hook(frame, event, arg):
                if event == 'line':
                    line_no = frame.f_lineno
                    if line_no in self.breakpoints:
                        self.handle_breakpoint(frame, line_no)
                        
            sys.settrace(debug_hook)
            
            # Execute the code
            exec(code, global_vars, local_vars)
            
            sys.settrace(None)
            
        except Exception as e:
            self.debug_output.append(f"Error: {e}")
            traceback.print_exc()
            
    def handle_breakpoint(self, frame, line_no: int):
        """Handle breakpoint hit"""
        self.current_line = line_no
        self.variables = frame.f_locals.copy()
        self.call_stack = self.get_call_stack(frame)
        
        self.debug_output.append(f"Breakpoint hit at line {line_no}")
        
    def get_call_stack(self, frame) -> List[Dict]:
        """Get current call stack"""
        stack = []
        current_frame = frame
        
        while current_frame:
            stack.append({
                'filename': current_frame.f_code.co_filename,
                'function': current_frame.f_code.co_name,
                'line': current_frame.f_lineno,
                'locals': current_frame.f_locals.copy()
            })
            current_frame = current_frame.f_back
            
        return stack
        
    def add_breakpoint(self, line: int):
        """Add a breakpoint"""
        self.breakpoints.add(line)
        
    def remove_breakpoint(self, line: int):
        """Remove a breakpoint"""
        self.breakpoints.discard(line)
        
    def clear_breakpoints(self):
        """Clear all breakpoints"""
        self.breakpoints.clear()
        
    def get_breakpoints(self) -> set:
        """Get all breakpoints"""
        return self.breakpoints.copy()
        
    def step_over(self):
        """Step over current line"""
        if self.is_debugging:
            self.debug_output.append("Step over")
            
    def step_into(self):
        """Step into function call"""
        if self.is_debugging:
            self.debug_output.append("Step into")
            
    def step_out(self):
        """Step out of current function"""
        if self.is_debugging:
            self.debug_output.append("Step out")
            
    def continue_execution(self):
        """Continue execution"""
        if self.is_debugging:
            self.debug_output.append("Continue execution")
            
    def stop_debugging(self):
        """Stop debugging"""
        self.is_debugging = False
        self.debug_output.append("Debugging stopped")
        
    def get_variables(self) -> Dict[str, Any]:
        """Get current variables"""
        return self.variables.copy()
        
    def get_call_stack_info(self) -> List[Dict]:
        """Get call stack information"""
        return self.call_stack.copy()
        
    def get_debug_output(self) -> List[str]:
        """Get debug output"""
        return self.debug_output.copy()
        
    def evaluate_expression(self, expression: str) -> Any:
        """Evaluate expression in current context"""
        try:
            return eval(expression, {}, self.variables)
        except Exception as e:
            return f"Error: {e}"
            
    def set_variable(self, name: str, value: Any):
        """Set variable value"""
        self.variables[name] = value
        
    def get_current_line(self) -> int:
        """Get current line number"""
        return self.current_line
        
    def is_debugging_active(self) -> bool:
        """Check if debugging is active"""
        return self.is_debugging


class DebuggerUI(ttk.Frame):
    def __init__(self, parent, debugger: Debugger):
        super().__init__(parent)
        self.debugger = debugger
        self.setup_ui()
        
    def setup_ui(self):
        """Setup debugger UI"""
        # Debug controls
        controls_frame = ttk.Frame(self)
        controls_frame.pack(fill=tk.X, padx=5, pady=2)
        
        ttk.Button(controls_frame, text="Start", command=self.start_debug).pack(side=tk.LEFT, padx=2)
        ttk.Button(controls_frame, text="Stop", command=self.stop_debug).pack(side=tk.LEFT, padx=2)
        ttk.Button(controls_frame, text="Step Over", command=self.step_over).pack(side=tk.LEFT, padx=2)
        ttk.Button(controls_frame, text="Step Into", command=self.step_into).pack(side=tk.LEFT, padx=2)
        ttk.Button(controls_frame, text="Step Out", command=self.step_out).pack(side=tk.LEFT, padx=2)
        ttk.Button(controls_frame, text="Continue", command=self.continue_debug).pack(side=tk.LEFT, padx=2)
        
        # Debug info
        info_frame = ttk.Frame(self)
        info_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=2)
        
        # Variables
        variables_frame = ttk.LabelFrame(info_frame, text="Variables")
        variables_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=2)
        
        self.variables_tree = ttk.Treeview(variables_frame, columns=("value",), show="tree headings")
        self.variables_tree.heading("#0", text="Variable")
        self.variables_tree.heading("value", text="Value")
        self.variables_tree.pack(fill=tk.BOTH, expand=True)
        
        # Call stack
        stack_frame = ttk.LabelFrame(info_frame, text="Call Stack")
        stack_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=2)
        
        self.stack_tree = ttk.Treeview(stack_frame, columns=("line",), show="tree headings")
        self.stack_tree.heading("#0", text="Function")
        self.stack_tree.heading("line", text="Line")
        self.stack_tree.pack(fill=tk.BOTH, expand=True)
        
        # Debug output
        output_frame = ttk.LabelFrame(self, text="Debug Output")
        output_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=2)
        
        self.output_text = tk.Text(output_frame, height=6, wrap=tk.WORD)
        self.output_text.pack(fill=tk.BOTH, expand=True)
        
    def start_debug(self):
        """Start debugging"""
        # This would be called from the main application
        pass
        
    def stop_debug(self):
        """Stop debugging"""
        self.debugger.stop_debugging()
        self.update_ui()
        
    def step_over(self):
        """Step over"""
        self.debugger.step_over()
        self.update_ui()
        
    def step_into(self):
        """Step into"""
        self.debugger.step_into()
        self.update_ui()
        
    def step_out(self):
        """Step out"""
        self.debugger.step_out()
        self.update_ui()
        
    def continue_debug(self):
        """Continue debugging"""
        self.debugger.continue_execution()
        self.update_ui()
        
    def update_ui(self):
        """Update debugger UI"""
        # Update variables
        for item in self.variables_tree.get_children():
            self.variables_tree.delete(item)
            
        variables = self.debugger.get_variables()
        for name, value in variables.items():
            self.variables_tree.insert("", "end", text=name, values=(str(value),))
            
        # Update call stack
        for item in self.stack_tree.get_children():
            self.stack_tree.delete(item)
            
        call_stack = self.debugger.get_call_stack_info()
        for frame in call_stack:
            self.stack_tree.insert("", "end", text=frame['function'], 
                                 values=(frame['line'],))
            
        # Update output
        self.output_text.delete(1.0, tk.END)
        output = self.debugger.get_debug_output()
        for line in output:
            self.output_text.insert(tk.END, line + "\n")
            
    def add_breakpoint(self, line: int):
        """Add breakpoint"""
        self.debugger.add_breakpoint(line)
        
    def remove_breakpoint(self, line: int):
        """Remove breakpoint"""
        self.debugger.remove_breakpoint(line) 