"""
Theme Manager Module
Manages different color themes and visual styles
"""

import tkinter as tk
from tkinter import ttk
from typing import Dict, Any

class ThemeManager:
    def __init__(self):
        self.current_theme = "dark"
        self.themes = {
            "dark": {
                "name": "Dark",
                "description": "Dark theme with high contrast",
                "colors": {
                    "bg": "#1e1e1e",
                    "fg": "#d4d4d4",
                    "select_bg": "#264f78",
                    "select_fg": "#ffffff",
                    "insert_bg": "#ffffff",
                    "cursor": "#ffffff",
                    "line_numbers_bg": "#252526",
                    "line_numbers_fg": "#858585",
                    "sidebar_bg": "#252526",
                    "sidebar_fg": "#cccccc",
                    "status_bg": "#007acc",
                    "status_fg": "#ffffff",
                    "menu_bg": "#2d2d30",
                    "menu_fg": "#cccccc",
                    "button_bg": "#3c3c3c",
                    "button_fg": "#cccccc",
                    "entry_bg": "#3c3c3c",
                    "entry_fg": "#cccccc",
                    "tree_bg": "#252526",
                    "tree_fg": "#cccccc",
                    "notebook_bg": "#1e1e1e",
                    "notebook_fg": "#cccccc",
                    "terminal_bg": "#0c0c0c",
                    "terminal_fg": "#ffffff",
                    "error_bg": "#a31515",
                    "error_fg": "#ffffff",
                    "warning_bg": "#d7ba7d",
                    "warning_fg": "#000000",
                    "info_bg": "#007acc",
                    "info_fg": "#ffffff",
                    "success_bg": "#6a9955",
                    "success_fg": "#ffffff"
                },
                "syntax_colors": {
                    "keyword": "#569cd6",
                    "string": "#ce9178",
                    "comment": "#6a9955",
                    "number": "#b5cea8",
                    "function": "#dcdcaa",
                    "class": "#4ec9b0",
                    "operator": "#d4d4d4",
                    "default": "#d4d4d4"
                }
            },
            "light": {
                "name": "Light",
                "description": "Light theme with good readability",
                "colors": {
                    "bg": "#ffffff",
                    "fg": "#000000",
                    "select_bg": "#add6ff",
                    "select_fg": "#000000",
                    "insert_bg": "#000000",
                    "cursor": "#000000",
                    "line_numbers_bg": "#f3f3f3",
                    "line_numbers_fg": "#666666",
                    "sidebar_bg": "#f3f3f3",
                    "sidebar_fg": "#333333",
                    "status_bg": "#007acc",
                    "status_fg": "#ffffff",
                    "menu_bg": "#f3f3f3",
                    "menu_fg": "#333333",
                    "button_bg": "#e1e1e1",
                    "button_fg": "#333333",
                    "entry_bg": "#ffffff",
                    "entry_fg": "#333333",
                    "tree_bg": "#ffffff",
                    "tree_fg": "#333333",
                    "notebook_bg": "#ffffff",
                    "notebook_fg": "#333333",
                    "terminal_bg": "#ffffff",
                    "terminal_fg": "#000000",
                    "error_bg": "#ff0000",
                    "error_fg": "#ffffff",
                    "warning_bg": "#ffff00",
                    "warning_fg": "#000000",
                    "info_bg": "#007acc",
                    "info_fg": "#ffffff",
                    "success_bg": "#00ff00",
                    "success_fg": "#000000"
                },
                "syntax_colors": {
                    "keyword": "#0000ff",
                    "string": "#a31515",
                    "comment": "#008000",
                    "number": "#098658",
                    "function": "#795e26",
                    "class": "#267f99",
                    "operator": "#000000",
                    "default": "#000000"
                }
            },
            "blue": {
                "name": "Blue",
                "description": "Blue-themed dark theme",
                "colors": {
                    "bg": "#0d1117",
                    "fg": "#c9d1d9",
                    "select_bg": "#1f6feb",
                    "select_fg": "#ffffff",
                    "insert_bg": "#ffffff",
                    "cursor": "#ffffff",
                    "line_numbers_bg": "#0d1117",
                    "line_numbers_fg": "#484f58",
                    "sidebar_bg": "#161b22",
                    "sidebar_fg": "#c9d1d9",
                    "status_bg": "#1f6feb",
                    "status_fg": "#ffffff",
                    "menu_bg": "#161b22",
                    "menu_fg": "#c9d1d9",
                    "button_bg": "#21262d",
                    "button_fg": "#c9d1d9",
                    "entry_bg": "#21262d",
                    "entry_fg": "#c9d1d9",
                    "tree_bg": "#0d1117",
                    "tree_fg": "#c9d1d9",
                    "notebook_bg": "#0d1117",
                    "notebook_fg": "#c9d1d9",
                    "terminal_bg": "#0d1117",
                    "terminal_fg": "#c9d1d9",
                    "error_bg": "#f85149",
                    "error_fg": "#ffffff",
                    "warning_bg": "#d29922",
                    "warning_fg": "#ffffff",
                    "info_bg": "#1f6feb",
                    "info_fg": "#ffffff",
                    "success_bg": "#238636",
                    "success_fg": "#ffffff"
                },
                "syntax_colors": {
                    "keyword": "#ff7b72",
                    "string": "#a5d6ff",
                    "comment": "#8b949e",
                    "number": "#79c0ff",
                    "function": "#d2a8ff",
                    "class": "#ffa657",
                    "operator": "#c9d1d9",
                    "default": "#c9d1d9"
                }
            },
            "green": {
                "name": "Green",
                "description": "Green-themed dark theme",
                "colors": {
                    "bg": "#0a0a0a",
                    "fg": "#00ff00",
                    "select_bg": "#004400",
                    "select_fg": "#00ff00",
                    "insert_bg": "#00ff00",
                    "cursor": "#00ff00",
                    "line_numbers_bg": "#0a0a0a",
                    "line_numbers_fg": "#008800",
                    "sidebar_bg": "#0a0a0a",
                    "sidebar_fg": "#00ff00",
                    "status_bg": "#004400",
                    "status_fg": "#00ff00",
                    "menu_bg": "#0a0a0a",
                    "menu_fg": "#00ff00",
                    "button_bg": "#004400",
                    "button_fg": "#00ff00",
                    "entry_bg": "#0a0a0a",
                    "entry_fg": "#00ff00",
                    "tree_bg": "#0a0a0a",
                    "tree_fg": "#00ff00",
                    "notebook_bg": "#0a0a0a",
                    "notebook_fg": "#00ff00",
                    "terminal_bg": "#0a0a0a",
                    "terminal_fg": "#00ff00",
                    "error_bg": "#440000",
                    "error_fg": "#ff0000",
                    "warning_bg": "#444400",
                    "warning_fg": "#ffff00",
                    "info_bg": "#004400",
                    "info_fg": "#00ff00",
                    "success_bg": "#004400",
                    "success_fg": "#00ff00"
                },
                "syntax_colors": {
                    "keyword": "#00ffff",
                    "string": "#ffff00",
                    "comment": "#888888",
                    "number": "#ff00ff",
                    "function": "#00ffff",
                    "class": "#ff8800",
                    "operator": "#00ff00",
                    "default": "#00ff00"
                }
            }
        }
        
    def get_theme(self, theme_name: str = None) -> Dict[str, Any]:
        """Get theme configuration"""
        if theme_name is None:
            theme_name = self.current_theme
        return self.themes.get(theme_name, self.themes["dark"])
        
    def get_available_themes(self) -> list:
        """Get list of available themes"""
        return list(self.themes.keys())
        
    def apply_theme(self, theme_name: str, root: tk.Tk = None):
        """Apply theme to the application"""
        if theme_name not in self.themes:
            print(f"Theme '{theme_name}' not found")
            return
            
        self.current_theme = theme_name
        theme = self.get_theme(theme_name)
        
        if root:
            self._apply_to_widget(root, theme)
            
    def _apply_to_widget(self, widget: tk.Widget, theme: Dict[str, Any]):
        """Apply theme to a widget and its children"""
        colors = theme["colors"]
        
        # Apply to current widget
        try:
            if isinstance(widget, tk.Text):
                widget.configure(
                    bg=colors["bg"],
                    fg=colors["fg"],
                    selectbackground=colors["select_bg"],
                    selectforeground=colors["select_fg"],
                    insertbackground=colors["insert_bg"]
                )
            elif isinstance(widget, tk.Entry):
                widget.configure(
                    bg=colors["entry_bg"],
                    fg=colors["entry_fg"],
                    insertbackground=colors["insert_bg"]
                )
            elif isinstance(widget, tk.Button):
                widget.configure(
                    bg=colors["button_bg"],
                    fg=colors["button_fg"]
                )
            elif isinstance(widget, tk.Menu):
                widget.configure(
                    bg=colors["menu_bg"],
                    fg=colors["menu_fg"]
                )
            elif isinstance(widget, ttk.Treeview):
                style = ttk.Style()
                style.configure("Treeview",
                              background=colors["tree_bg"],
                              foreground=colors["tree_fg"],
                              fieldbackground=colors["tree_bg"])
            elif isinstance(widget, ttk.Notebook):
                style = ttk.Style()
                style.configure("TNotebook",
                              background=colors["notebook_bg"])
                style.configure("TNotebook.Tab",
                              background=colors["notebook_bg"],
                              foreground=colors["notebook_fg"])
            elif isinstance(widget, ttk.Frame):
                widget.configure(style="TFrame")
                style = ttk.Style()
                style.configure("TFrame",
                              background=colors["bg"])
        except Exception as e:
            print(f"Error applying theme to widget: {e}")
            
        # Apply to children
        for child in widget.winfo_children():
            self._apply_to_widget(child, theme)
            
    def get_color(self, color_name: str, theme_name: str = None) -> str:
        """Get a specific color from the current theme"""
        theme = self.get_theme(theme_name)
        return theme["colors"].get(color_name, "#000000")
        
    def get_syntax_color(self, token_type: str, theme_name: str = None) -> str:
        """Get syntax highlighting color"""
        theme = self.get_theme(theme_name)
        return theme["syntax_colors"].get(token_type, theme["syntax_colors"]["default"])
        
    def create_style(self, style_name: str, theme_name: str = None):
        """Create a ttk style for the current theme"""
        theme = self.get_theme(theme_name)
        colors = theme["colors"]
        
        style = ttk.Style()
        
        # Configure common styles
        style.configure("TFrame",
                       background=colors["bg"])
        style.configure("TLabel",
                       background=colors["bg"],
                       foreground=colors["fg"])
        style.configure("TButton",
                       background=colors["button_bg"],
                       foreground=colors["button_fg"])
        style.configure("TEntry",
                       fieldbackground=colors["entry_bg"],
                       foreground=colors["entry_fg"])
        style.configure("TNotebook",
                       background=colors["notebook_bg"])
        style.configure("TNotebook.Tab",
                       background=colors["notebook_bg"],
                       foreground=colors["notebook_fg"])
        style.configure("Treeview",
                       background=colors["tree_bg"],
                       foreground=colors["tree_fg"],
                       fieldbackground=colors["tree_bg"])
        style.configure("Treeview.Heading",
                       background=colors["tree_bg"],
                       foreground=colors["tree_fg"])
        
        return style
        
    def get_theme_info(self, theme_name: str) -> Dict[str, str]:
        """Get theme information"""
        theme = self.get_theme(theme_name)
        return {
            "name": theme["name"],
            "description": theme["description"]
        }
        
    def add_custom_theme(self, name: str, theme_config: Dict[str, Any]):
        """Add a custom theme"""
        self.themes[name] = theme_config
        
    def remove_theme(self, theme_name: str):
        """Remove a theme (except default themes)"""
        if theme_name in ["dark", "light"]:
            print("Cannot remove default themes")
            return
            
        if theme_name in self.themes:
            del self.themes[theme_name]
            
    def export_theme(self, theme_name: str, file_path: str):
        """Export theme to file"""
        import json
        theme = self.get_theme(theme_name)
        try:
            with open(file_path, 'w') as f:
                json.dump(theme, f, indent=2)
        except Exception as e:
            print(f"Error exporting theme: {e}")
            
    def import_theme(self, file_path: str, theme_name: str):
        """Import theme from file"""
        import json
        try:
            with open(file_path, 'r') as f:
                theme_config = json.load(f)
                self.add_custom_theme(theme_name, theme_config)
        except Exception as e:
            print(f"Error importing theme: {e}")
            
    def get_current_theme_name(self) -> str:
        """Get current theme name"""
        return self.current_theme
        
    def is_dark_theme(self, theme_name: str = None) -> bool:
        """Check if theme is dark"""
        if theme_name is None:
            theme_name = self.current_theme
        return theme_name in ["dark", "blue", "green"] 