"""
Settings Module
Manages application configuration and user preferences
"""

import json
import os
from typing import Dict, Any, Optional

class Settings:
    def __init__(self):
        self.settings_file = "settings.json"
        self.default_settings = {
            "theme": "dark",
            "font_family": "Consolas",
            "font_size": 12,
            "tab_size": 4,
            "auto_save": True,
            "auto_save_interval": 300,  # seconds
            "show_line_numbers": True,
            "show_status_bar": True,
            "show_minimap": False,
            "word_wrap": False,
            "highlight_current_line": True,
            "bracket_matching": True,
            "auto_indent": True,
            "syntax_highlighting": True,
            "ai_enabled": True,
            "terminal_enabled": True,
            "debugger_enabled": True,
            "extensions_enabled": True,
            "recent_files_limit": 20,
            "window_width": 1400,
            "window_height": 900,
            "sidebar_width": 250,
            "terminal_height": 200,
            "output_height": 150,
            "language": "python",
            "encoding": "utf-8",
            "line_ending": "lf",  # lf, crlf, cr
            "trim_trailing_whitespace": True,
            "insert_final_newline": True,
            "rulers": [80, 120],
            "word_separators": "`~!@#$%^&*()-=+[{]}\\|;:'\",.<>/?",
            "auto_complete": True,
            "snippets_enabled": True,
            "format_on_save": False,
            "lint_on_save": False,
            "git_integration": True,
            "backup_enabled": True,
            "backup_interval": 600,  # seconds
            "max_backups": 10,
            "keybindings": {
                "new_file": "Ctrl+N",
                "open_file": "Ctrl+O",
                "save_file": "Ctrl+S",
                "save_as": "Ctrl+Shift+S",
                "undo": "Ctrl+Z",
                "redo": "Ctrl+Y",
                "cut": "Ctrl+X",
                "copy": "Ctrl+C",
                "paste": "Ctrl+V",
                "find": "Ctrl+F",
                "replace": "Ctrl+H",
                "run_file": "F5",
                "debug_file": "F6",
                "stop_execution": "Shift+F5",
                "toggle_sidebar": "Ctrl+B",
                "toggle_terminal": "Ctrl+`",
                "zoom_in": "Ctrl+=",
                "zoom_out": "Ctrl+-",
                "reset_zoom": "Ctrl+0",
                "generate_code": "Ctrl+Shift+G",
                "explain_code": "Ctrl+Shift+E",
                "fix_bugs": "Ctrl+Shift+F",
                "optimize_code": "Ctrl+Shift+O",
                "add_comments": "Ctrl+Shift+C"
            },
            "ai_settings": {
                "model": "gemini-pro",
                "temperature": 0.7,
                "max_tokens": 2048,
                "top_p": 0.9,
                "frequency_penalty": 0.0,
                "presence_penalty": 0.0
            },
            "terminal_settings": {
                "shell": "default",
                "font_family": "Consolas",
                "font_size": 10,
                "background_color": "#1e1e1e",
                "foreground_color": "#ffffff",
                "cursor_color": "#ffffff",
                "selection_color": "#264f78"
            },
            "debugger_settings": {
                "break_on_exceptions": True,
                "show_variables": True,
                "show_call_stack": True,
                "show_breakpoints": True,
                "step_into_functions": True,
                "evaluate_expressions": True
            },
            "extensions": {
                "enabled": [],
                "disabled": [],
                "auto_update": True,
                "check_updates_interval": 86400  # 24 hours
            }
        }
        
        self.settings = self.default_settings.copy()
        self.load()
        
    def load(self):
        """Load settings from file"""
        try:
            if os.path.exists(self.settings_file):
                with open(self.settings_file, 'r', encoding='utf-8') as f:
                    loaded_settings = json.load(f)
                    # Merge with default settings to ensure all keys exist
                    self.settings.update(loaded_settings)
        except Exception as e:
            print(f"Error loading settings: {e}")
            
    def save(self):
        """Save settings to file"""
        try:
            with open(self.settings_file, 'w', encoding='utf-8') as f:
                json.dump(self.settings, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving settings: {e}")
            
    def get(self, key: str, default: Any = None) -> Any:
        """Get a setting value"""
        return self.settings.get(key, default)
        
    def set(self, key: str, value: Any):
        """Set a setting value"""
        self.settings[key] = value
        self.save()
        
    def reset(self, key: str = None):
        """Reset settings to default"""
        if key:
            if key in self.default_settings:
                self.settings[key] = self.default_settings[key]
        else:
            self.settings = self.default_settings.copy()
        self.save()
        
    def get_all(self) -> Dict[str, Any]:
        """Get all settings"""
        return self.settings.copy()
        
    def update(self, new_settings: Dict[str, Any]):
        """Update multiple settings at once"""
        self.settings.update(new_settings)
        self.save()
        
    def get_theme(self) -> str:
        """Get current theme"""
        return self.get("theme", "dark")
        
    def set_theme(self, theme: str):
        """Set theme"""
        self.set("theme", theme)
        
    def get_font_settings(self) -> Dict[str, Any]:
        """Get font settings"""
        return {
            "family": self.get("font_family", "Consolas"),
            "size": self.get("font_size", 12)
        }
        
    def set_font_settings(self, family: str, size: int):
        """Set font settings"""
        self.set("font_family", family)
        self.set("font_size", size)
        
    def get_window_size(self) -> tuple:
        """Get window size"""
        return (
            self.get("window_width", 1400),
            self.get("window_height", 900)
        )
        
    def set_window_size(self, width: int, height: int):
        """Set window size"""
        self.set("window_width", width)
        self.set("window_height", height)
        
    def get_keybinding(self, action: str) -> str:
        """Get keybinding for an action"""
        keybindings = self.get("keybindings", {})
        return keybindings.get(action, "")
        
    def set_keybinding(self, action: str, keybinding: str):
        """Set keybinding for an action"""
        keybindings = self.get("keybindings", {})
        keybindings[action] = keybinding
        self.set("keybindings", keybindings)
        
    def get_ai_settings(self) -> Dict[str, Any]:
        """Get AI settings"""
        return self.get("ai_settings", {})
        
    def set_ai_settings(self, settings: Dict[str, Any]):
        """Set AI settings"""
        self.set("ai_settings", settings)
        
    def get_terminal_settings(self) -> Dict[str, Any]:
        """Get terminal settings"""
        return self.get("terminal_settings", {})
        
    def set_terminal_settings(self, settings: Dict[str, Any]):
        """Set terminal settings"""
        self.set("terminal_settings", settings)
        
    def get_debugger_settings(self) -> Dict[str, Any]:
        """Get debugger settings"""
        return self.get("debugger_settings", {})
        
    def set_debugger_settings(self, settings: Dict[str, Any]):
        """Set debugger settings"""
        self.set("debugger_settings", settings)
        
    def get_extension_settings(self) -> Dict[str, Any]:
        """Get extension settings"""
        return self.get("extensions", {})
        
    def set_extension_settings(self, settings: Dict[str, Any]):
        """Set extension settings"""
        self.set("extensions", settings)
        
    def is_enabled(self, feature: str) -> bool:
        """Check if a feature is enabled"""
        return self.get(f"{feature}_enabled", True)
        
    def enable_feature(self, feature: str):
        """Enable a feature"""
        self.set(f"{feature}_enabled", True)
        
    def disable_feature(self, feature: str):
        """Disable a feature"""
        self.set(f"{feature}_enabled", False)
        
    def get_recent_files(self) -> list:
        """Get recent files list"""
        return self.get("recent_files", [])
        
    def add_recent_file(self, file_path: str):
        """Add file to recent files"""
        recent_files = self.get_recent_files()
        if file_path in recent_files:
            recent_files.remove(file_path)
        recent_files.insert(0, file_path)
        
        # Limit the number of recent files
        limit = self.get("recent_files_limit", 20)
        recent_files = recent_files[:limit]
        
        self.set("recent_files", recent_files)
        
    def clear_recent_files(self):
        """Clear recent files list"""
        self.set("recent_files", [])
        
    def get_favorites(self) -> list:
        """Get favorites list"""
        return self.get("favorites", [])
        
    def add_favorite(self, file_path: str):
        """Add file to favorites"""
        favorites = self.get_favorites()
        if file_path not in favorites:
            favorites.append(file_path)
            self.set("favorites", favorites)
            
    def remove_favorite(self, file_path: str):
        """Remove file from favorites"""
        favorites = self.get_favorites()
        if file_path in favorites:
            favorites.remove(file_path)
            self.set("favorites", favorites)
            
    def clear_favorites(self):
        """Clear favorites list"""
        self.set("favorites", [])
        
    def export_settings(self, file_path: str):
        """Export settings to file"""
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(self.settings, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error exporting settings: {e}")
            
    def import_settings(self, file_path: str):
        """Import settings from file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                imported_settings = json.load(f)
                self.settings.update(imported_settings)
                self.save()
        except Exception as e:
            print(f"Error importing settings: {e}")
            
    def validate_settings(self) -> Dict[str, list]:
        """Validate settings and return any issues"""
        issues = {
            "warnings": [],
            "errors": []
        }
        
        # Check font settings
        font_family = self.get("font_family")
        if not font_family:
            issues["errors"].append("Font family is not set")
            
        font_size = self.get("font_size")
        if not isinstance(font_size, int) or font_size < 8 or font_size > 72:
            issues["warnings"].append("Font size should be between 8 and 72")
            
        # Check window size
        width = self.get("window_width")
        height = self.get("window_height")
        if width < 400 or height < 300:
            issues["warnings"].append("Window size is very small")
            
        # Check AI settings
        ai_settings = self.get("ai_settings", {})
        temperature = ai_settings.get("temperature", 0.7)
        if not 0 <= temperature <= 1:
            issues["warnings"].append("AI temperature should be between 0 and 1")
            
        return issues
        
    def get_default_settings(self) -> Dict[str, Any]:
        """Get default settings"""
        return self.default_settings.copy()
        
    def reset_to_defaults(self):
        """Reset all settings to default values"""
        self.settings = self.default_settings.copy()
        self.save() 