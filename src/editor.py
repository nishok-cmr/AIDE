"""
Code Editor Module
Provides a rich text editor with syntax highlighting and advanced features
"""

import tkinter as tk
from tkinter import ttk, scrolledtext
import re
from pygments import highlight
from pygments.lexers import get_lexer_by_name, TextLexer
from pygments.formatters import HtmlFormatter
import os

class CodeEditor(scrolledtext.ScrolledText):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        
        # Configure editor
        self.configure(
            font=("Consolas", 10),
            bg="#1e1e1e",
            fg="#d4d4d4",
            insertbackground="#ffffff",
            selectbackground="#264f78",
            selectforeground="#ffffff",
            undo=True,
            maxundo=100
        )
        
        # Line numbers
        self.line_numbers = LineNumbers(self)
        self.line_numbers.pack(side=tk.LEFT, fill=tk.Y)
        
        # Syntax highlighting
        self.syntax_highlighter = SyntaxHighlighter(self)
        
        # Auto-indent
        self.bind("<Return>", self.auto_indent)
        self.bind("<Tab>", self.handle_tab)
        self.bind("<Shift-Tab>", self.handle_shift_tab)
        
        # Bracket matching
        self.bind("<KeyRelease>", self.on_key_release)
        
        # File path
        self.file_path = None
        self.file_type = None
        
    def auto_indent(self, event):
        """Auto-indent on new line"""
        current_line = self.get("insert linestart", "insert")
        match = re.match(r'^(\s+)', current_line)
        indent = match.group(1) if match else ""
        
        # Add extra indent for certain constructs
        if re.search(r':\s*$', current_line.strip()):
            indent += "    "
            
        self.insert("insert", f"\n{indent}")
        return "break"
        
    def handle_tab(self, event):
        """Handle tab key"""
        if self.tag_ranges("sel"):
            # Indent selected lines
            self.indent_selection()
            return "break"
        else:
            # Insert spaces
            self.insert("insert", "    ")
            return "break"
            
    def handle_shift_tab(self, event):
        """Handle shift+tab key"""
        if self.tag_ranges("sel"):
            # Unindent selected lines
            self.unindent_selection()
            return "break"
            
    def indent_selection(self):
        """Indent selected lines"""
        try:
            start_line = self.index("sel.first").split('.')[0]
            end_line = self.index("sel.last").split('.')[0]
            
            for line_num in range(int(start_line), int(end_line) + 1):
                line_start = f"{line_num}.0"
                line_end = f"{line_num}.end"
                line_content = self.get(line_start, line_end)
                self.delete(line_start, line_end)
                self.insert(line_start, "    " + line_content)
        except tk.TclError:
            pass
            
    def unindent_selection(self):
        """Unindent selected lines"""
        try:
            start_line = self.index("sel.first").split('.')[0]
            end_line = self.index("sel.last").split('.')[0]
            
            for line_num in range(int(start_line), int(end_line) + 1):
                line_start = f"{line_num}.0"
                line_end = f"{line_num}.end"
                line_content = self.get(line_start, line_end)
                
                if line_content.startswith("    "):
                    self.delete(line_start, line_end)
                    self.insert(line_start, line_content[4:])
        except tk.TclError:
            pass
            
    def on_key_release(self, event):
        """Handle key release events"""
        self.update_line_numbers()
        self.syntax_highlighter.highlight()
        
    def update_line_numbers(self):
        """Update line numbers display"""
        self.line_numbers.update_numbers()
        
    def set_file_type(self, file_path):
        """Set file type based on extension"""
        if file_path:
            ext = os.path.splitext(file_path)[1].lower()
            self.file_type = ext
            self.syntax_highlighter.set_language(ext)
            
    def get_current_line(self):
        """Get current line number"""
        return int(self.index("insert").split('.')[0])
        
    def get_current_column(self):
        """Get current column number"""
        return int(self.index("insert").split('.')[1])
        
    def goto_line(self, line_number):
        """Go to specific line"""
        self.see(f"{line_number}.0")
        self.mark_set("insert", f"{line_number}.0")
        
    def find_text(self, text, case_sensitive=False):
        """Find text in editor"""
        self.tag_remove("search", "1.0", tk.END)
        
        if not text:
            return
            
        flags = 0 if case_sensitive else re.IGNORECASE
        pattern = re.escape(text)
        
        for match in re.finditer(pattern, self.get("1.0", tk.END), flags):
            start = f"1.0+{match.start()}c"
            end = f"1.0+{match.end()}c"
            self.tag_add("search", start, end)
            
        self.tag_config("search", background="yellow", foreground="black")
        
    def replace_text(self, find_text, replace_text, case_sensitive=False):
        """Replace text in editor"""
        content = self.get("1.0", tk.END)
        flags = 0 if case_sensitive else re.IGNORECASE
        
        new_content = re.sub(re.escape(find_text), replace_text, content, flags=flags)
        self.delete("1.0", tk.END)
        self.insert("1.0", new_content)


class LineNumbers(tk.Canvas):
    def __init__(self, editor):
        super().__init__(editor, width=50, bg="#252526", highlightthickness=0)
        self.editor = editor
        self.font = ("Consolas", 10)
        
    def update_numbers(self):
        """Update line numbers"""
        self.delete("all")
        
        # Get total lines
        total_lines = int(self.editor.index("end-1c").split('.')[0])
        
        # Draw line numbers
        for i in range(1, total_lines + 1):
            y = (i - 1) * 20  # Approximate line height
            self.create_text(40, y + 10, text=str(i), 
                           fill="#858585", font=self.font, anchor="e")


class SyntaxHighlighter:
    def __init__(self, editor):
        self.editor = editor
        self.language = "text"
        self.lexer = TextLexer()
        
        # Configure tags
        self.setup_tags()
        
    def setup_tags(self):
        """Setup syntax highlighting tags"""
        tags = {
            "keyword": {"foreground": "#569cd6"},
            "string": {"foreground": "#ce9178"},
            "comment": {"foreground": "#6a9955"},
            "number": {"foreground": "#b5cea8"},
            "function": {"foreground": "#dcdcaa"},
            "class": {"foreground": "#4ec9b0"},
            "operator": {"foreground": "#d4d4d4"},
            "default": {"foreground": "#d4d4d4"}
        }
        
        for tag, config in tags.items():
            self.editor.tag_configure(tag, **config)
            
    def set_language(self, file_extension):
        """Set language based on file extension"""
        extension_map = {
            ".py": "python",
            ".js": "javascript",
            ".html": "html",
            ".css": "css",
            ".json": "json",
            ".xml": "xml",
            ".java": "java",
            ".cpp": "cpp",
            ".c": "c",
            ".php": "php",
            ".rb": "ruby",
            ".go": "go",
            ".rs": "rust",
            ".swift": "swift",
            ".kt": "kotlin",
            ".scala": "scala",
            ".sql": "sql",
            ".sh": "bash",
            ".md": "markdown",
            ".yaml": "yaml",
            ".yml": "yaml",
            ".toml": "toml",
            ".ini": "ini",
            ".conf": "ini"
        }
        
        self.language = extension_map.get(file_extension, "text")
        
        try:
            self.lexer = get_lexer_by_name(self.language)
        except:
            self.lexer = TextLexer()
            
    def highlight(self):
        """Apply syntax highlighting"""
        # Remove existing tags
        for tag in ["keyword", "string", "comment", "number", "function", "class", "operator"]:
            self.editor.tag_remove(tag, "1.0", tk.END)
            
        # Get content
        content = self.editor.get("1.0", tk.END)
        
        # Apply highlighting based on language
        if self.language == "python":
            self.highlight_python(content)
        elif self.language == "javascript":
            self.highlight_javascript(content)
        elif self.language == "html":
            self.highlight_html(content)
        elif self.language == "css":
            self.highlight_css(content)
        else:
            self.highlight_generic(content)
            
    def highlight_python(self, content):
        """Highlight Python code"""
        keywords = [
            "False", "None", "True", "and", "as", "assert", "async", "await",
            "break", "class", "continue", "def", "del", "elif", "else", "except",
            "finally", "for", "from", "global", "if", "import", "in", "is",
            "lambda", "nonlocal", "not", "or", "pass", "raise", "return",
            "try", "while", "with", "yield"
        ]
        
        # Highlight keywords
        for keyword in keywords:
            self.highlight_pattern(r'\b' + keyword + r'\b', "keyword")
            
        # Highlight strings
        self.highlight_pattern(r'"[^"]*"', "string")
        self.highlight_pattern(r"'[^']*'", "string")
        self.highlight_pattern(r'"""[^"]*"""', "string")
        self.highlight_pattern(r"'''[^']*'''", "string")
        
        # Highlight comments
        self.highlight_pattern(r'#.*$', "comment", re.MULTILINE)
        
        # Highlight numbers
        self.highlight_pattern(r'\b\d+\b', "number")
        self.highlight_pattern(r'\b\d+\.\d+\b', "number")
        
        # Highlight function definitions
        self.highlight_pattern(r'def\s+(\w+)', "function")
        
        # Highlight class definitions
        self.highlight_pattern(r'class\s+(\w+)', "class")
        
    def highlight_javascript(self, content):
        """Highlight JavaScript code"""
        keywords = [
            "break", "case", "catch", "class", "const", "continue", "debugger",
            "default", "delete", "do", "else", "export", "extends", "finally",
            "for", "function", "if", "import", "in", "instanceof", "let",
            "new", "return", "super", "switch", "this", "throw", "try",
            "typeof", "var", "void", "while", "with", "yield"
        ]
        
        # Highlight keywords
        for keyword in keywords:
            self.highlight_pattern(r'\b' + keyword + r'\b', "keyword")
            
        # Highlight strings
        self.highlight_pattern(r'"[^"]*"', "string")
        self.highlight_pattern(r"'[^']*'", "string")
        self.highlight_pattern(r'`[^`]*`', "string")
        
        # Highlight comments
        self.highlight_pattern(r'//.*$', "comment", re.MULTILINE)
        self.highlight_pattern(r'/\*.*?\*/', "comment", re.DOTALL)
        
        # Highlight numbers
        self.highlight_pattern(r'\b\d+\b', "number")
        
        # Highlight function definitions
        self.highlight_pattern(r'function\s+(\w+)', "function")
        self.highlight_pattern(r'(\w+)\s*[:=]\s*function', "function")
        
    def highlight_html(self, content):
        """Highlight HTML code"""
        # Highlight tags
        self.highlight_pattern(r'<[^>]+>', "keyword")
        
        # Highlight attributes
        self.highlight_pattern(r'\w+="[^"]*"', "string")
        
        # Highlight comments
        self.highlight_pattern(r'<!--.*?-->', "comment", re.DOTALL)
        
    def highlight_css(self, content):
        """Highlight CSS code"""
        # Highlight selectors
        self.highlight_pattern(r'[.#]?\w+', "keyword")
        
        # Highlight properties
        self.highlight_pattern(r'[a-z-]+(?=\s*:)', "function")
        
        # Highlight values
        self.highlight_pattern(r':\s*[^;]+', "string")
        
        # Highlight comments
        self.highlight_pattern(r'/\*.*?\*/', "comment", re.DOTALL)
        
    def highlight_generic(self, content):
        """Generic highlighting for other languages"""
        # Highlight strings
        self.highlight_pattern(r'"[^"]*"', "string")
        self.highlight_pattern(r"'[^']*'", "string")
        
        # Highlight numbers
        self.highlight_pattern(r'\b\d+\b', "number")
        
    def highlight_pattern(self, pattern, tag, flags=0):
        """Highlight text matching pattern with tag"""
        for match in re.finditer(pattern, self.editor.get("1.0", tk.END), flags):
            start = f"1.0+{match.start()}c"
            end = f"1.0+{match.end()}c"
            self.editor.tag_add(tag, start, end) 