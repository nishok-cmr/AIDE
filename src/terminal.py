"""
Terminal Module
Provides integrated terminal functionality
"""

import subprocess
import threading
import queue
import os
import sys
import tkinter as tk
from tkinter import ttk, scrolledtext
from typing import Optional, Dict, Any

class Terminal:
    def __init__(self):
        self.process = None
        self.is_running = False
        self.output_queue = queue.Queue()
        self.input_queue = queue.Queue()
        self.terminal_widget = None
        
    def setup_ui(self, parent):
        """Setup terminal UI"""
        self.terminal_widget = TerminalWidget(parent, self)
        
    def run_file(self, file_path: str):
        """Run a file in the terminal"""
        if not os.path.exists(file_path):
            print(f"File not found: {file_path}")
            return
            
        # Determine how to run the file based on extension
        ext = os.path.splitext(file_path)[1].lower()
        
        if ext == '.py':
            command = [sys.executable, file_path]
        elif ext == '.js':
            command = ['node', file_path]
        elif ext == '.html':
            command = ['start', file_path]  # Windows
        else:
            command = [file_path]
            
        self.execute_command(command)
        
    def execute_command(self, command: list):
        """Execute a command in the terminal"""
        try:
            if self.process and self.is_running:
                self.stop_execution()
                
            self.process = subprocess.Popen(
                command,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                stdin=subprocess.PIPE,
                text=True,
                bufsize=1,
                universal_newlines=True
            )
            
            self.is_running = True
            
            # Start output monitoring threads
            threading.Thread(target=self._monitor_output, daemon=True).start()
            threading.Thread(target=self._monitor_error, daemon=True).start()
            
        except Exception as e:
            print(f"Error executing command: {e}")
            
    def _monitor_output(self):
        """Monitor process output"""
        if self.process:
            for line in iter(self.process.stdout.readline, ''):
                if line:
                    self.output_queue.put(('output', line))
                    
    def _monitor_error(self):
        """Monitor process error output"""
        if self.process:
            for line in iter(self.process.stderr.readline, ''):
                if line:
                    self.output_queue.put(('error', line))
                    
    def send_input(self, text: str):
        """Send input to the running process"""
        if self.process and self.is_running:
            try:
                self.process.stdin.write(text + '\n')
                self.process.stdin.flush()
            except Exception as e:
                print(f"Error sending input: {e}")
                
    def stop_execution(self):
        """Stop the running process"""
        if self.process and self.is_running:
            try:
                self.process.terminate()
                self.process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                self.process.kill()
            except Exception as e:
                print(f"Error stopping process: {e}")
            finally:
                self.is_running = False
                self.process = None
                
    def is_executing(self) -> bool:
        """Check if a process is running"""
        return self.is_running and self.process is not None
        
    def get_output(self) -> list:
        """Get all output from the queue"""
        output = []
        while not self.output_queue.empty():
            try:
                output.append(self.output_queue.get_nowait())
            except queue.Empty:
                break
        return output


class TerminalWidget(ttk.Frame):
    def __init__(self, parent, terminal: Terminal):
        super().__init__(parent)
        self.terminal = terminal
        self.setup_ui()
        
    def setup_ui(self):
        """Setup terminal widget UI"""
        # Terminal output
        self.output_text = scrolledtext.ScrolledText(
            self,
            height=10,
            bg="#0c0c0c",
            fg="#ffffff",
            font=("Consolas", 10),
            wrap=tk.WORD
        )
        self.output_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=2)
        
        # Input frame
        input_frame = ttk.Frame(self)
        input_frame.pack(fill=tk.X, padx=5, pady=2)
        
        # Command input
        self.command_entry = ttk.Entry(input_frame)
        self.command_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        self.command_entry.bind("<Return>", self.execute_command)
        
        # Execute button
        ttk.Button(input_frame, text="Execute", command=self.execute_command).pack(side=tk.RIGHT)
        
        # Control buttons
        control_frame = ttk.Frame(self)
        control_frame.pack(fill=tk.X, padx=5, pady=2)
        
        ttk.Button(control_frame, text="Clear", command=self.clear_output).pack(side=tk.LEFT, padx=2)
        ttk.Button(control_frame, text="Stop", command=self.stop_execution).pack(side=tk.LEFT, padx=2)
        
        # Start output monitoring
        self.monitor_output()
        
    def execute_command(self, event=None):
        """Execute command from input"""
        command = self.command_entry.get().strip()
        if command:
            self.output_text.insert(tk.END, f"$ {command}\n")
            self.terminal.execute_command(command.split())
            self.command_entry.delete(0, tk.END)
            
    def clear_output(self):
        """Clear terminal output"""
        self.output_text.delete(1.0, tk.END)
        
    def stop_execution(self):
        """Stop current execution"""
        self.terminal.stop_execution()
        self.output_text.insert(tk.END, "Process stopped.\n")
        
    def monitor_output(self):
        """Monitor and display output"""
        output = self.terminal.get_output()
        for output_type, line in output:
            if output_type == 'error':
                self.output_text.insert(tk.END, line, 'error')
            else:
                self.output_text.insert(tk.END, line)
                
        self.output_text.see(tk.END)
        
        # Schedule next check
        self.after(100, self.monitor_output)
        
    def write_output(self, text: str, output_type: str = 'output'):
        """Write text to terminal output"""
        if output_type == 'error':
            self.output_text.insert(tk.END, text, 'error')
        else:
            self.output_text.insert(tk.END, text)
        self.output_text.see(tk.END) 