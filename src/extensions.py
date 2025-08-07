"""
Extensions Module
Manages plugins and extensions for the IDE
"""

import os
import json
import importlib
import importlib.util
from typing import Dict, List, Any, Optional
import tkinter as tk
from tkinter import ttk, messagebox

class ExtensionManager:
    def __init__(self):
        self.extensions = {}
        self.enabled_extensions = []
        self.disabled_extensions = []
        self.extensions_dir = "extensions"
        self.load_extensions()
        
    def load_extensions(self):
        """Load available extensions"""
        if not os.path.exists(self.extensions_dir):
            os.makedirs(self.extensions_dir)
            
        # Load extension configurations
        config_file = os.path.join(self.extensions_dir, "extensions.json")
        if os.path.exists(config_file):
            try:
                with open(config_file, 'r') as f:
                    config = json.load(f)
                    self.enabled_extensions = config.get("enabled", [])
                    self.disabled_extensions = config.get("disabled", [])
            except Exception as e:
                print(f"Error loading extension config: {e}")
                
        # Scan for extensions
        self.scan_extensions()
        
    def scan_extensions(self):
        """Scan for available extensions"""
        if not os.path.exists(self.extensions_dir):
            return
            
        for item in os.listdir(self.extensions_dir):
            item_path = os.path.join(self.extensions_dir, item)
            if os.path.isdir(item_path):
                self.load_extension(item_path)
                
    def load_extension(self, extension_path: str):
        """Load a single extension"""
        try:
            # Check for extension manifest
            manifest_file = os.path.join(extension_path, "manifest.json")
            if not os.path.exists(manifest_file):
                return
                
            with open(manifest_file, 'r') as f:
                manifest = json.load(f)
                
            extension_name = manifest.get("name", os.path.basename(extension_path))
            
            # Load extension module
            main_file = os.path.join(extension_path, manifest.get("main", "main.py"))
            if os.path.exists(main_file):
                spec = importlib.util.spec_from_file_location(extension_name, main_file)
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)
                
                self.extensions[extension_name] = {
                    "path": extension_path,
                    "manifest": manifest,
                    "module": module,
                    "enabled": extension_name in self.enabled_extensions
                }
                
        except Exception as e:
            print(f"Error loading extension {extension_path}: {e}")
            
    def enable_extension(self, extension_name: str) -> bool:
        """Enable an extension"""
        if extension_name in self.extensions:
            self.extensions[extension_name]["enabled"] = True
            if extension_name not in self.enabled_extensions:
                self.enabled_extensions.append(extension_name)
            if extension_name in self.disabled_extensions:
                self.disabled_extensions.remove(extension_name)
            self.save_extension_config()
            return True
        return False
        
    def disable_extension(self, extension_name: str) -> bool:
        """Disable an extension"""
        if extension_name in self.extensions:
            self.extensions[extension_name]["enabled"] = False
            if extension_name in self.enabled_extensions:
                self.enabled_extensions.remove(extension_name)
            if extension_name not in self.disabled_extensions:
                self.disabled_extensions.append(extension_name)
            self.save_extension_config()
            return True
        return False
        
    def save_extension_config(self):
        """Save extension configuration"""
        config = {
            "enabled": self.enabled_extensions,
            "disabled": self.disabled_extensions
        }
        
        config_file = os.path.join(self.extensions_dir, "extensions.json")
        try:
            with open(config_file, 'w') as f:
                json.dump(config, f, indent=2)
        except Exception as e:
            print(f"Error saving extension config: {e}")
            
    def get_extension_info(self, extension_name: str) -> Optional[Dict]:
        """Get extension information"""
        if extension_name in self.extensions:
            ext = self.extensions[extension_name]
            return {
                "name": extension_name,
                "version": ext["manifest"].get("version", "1.0.0"),
                "description": ext["manifest"].get("description", ""),
                "author": ext["manifest"].get("author", ""),
                "enabled": ext["enabled"],
                "path": ext["path"]
            }
        return None
        
    def get_all_extensions(self) -> Dict[str, Dict]:
        """Get all extensions"""
        return {name: self.get_extension_info(name) for name in self.extensions.keys()}
        
    def get_enabled_extensions(self) -> List[str]:
        """Get list of enabled extensions"""
        return self.enabled_extensions.copy()
        
    def get_disabled_extensions(self) -> List[str]:
        """Get list of disabled extensions"""
        return self.disabled_extensions.copy()
        
    def call_extension_method(self, extension_name: str, method_name: str, *args, **kwargs):
        """Call a method on an extension"""
        if extension_name in self.extensions and self.extensions[extension_name]["enabled"]:
            try:
                module = self.extensions[extension_name]["module"]
                if hasattr(module, method_name):
                    method = getattr(module, method_name)
                    return method(*args, **kwargs)
            except Exception as e:
                print(f"Error calling extension method {method_name}: {e}")
        return None
        
    def install_extension(self, extension_path: str) -> bool:
        """Install an extension from path"""
        try:
            # Copy extension to extensions directory
            extension_name = os.path.basename(extension_path)
            target_path = os.path.join(self.extensions_dir, extension_name)
            
            if os.path.exists(target_path):
                # Remove existing extension
                import shutil
                shutil.rmtree(target_path)
                
            # Copy new extension
            import shutil
            shutil.copytree(extension_path, target_path)
            
            # Load the extension
            self.load_extension(target_path)
            
            return True
        except Exception as e:
            print(f"Error installing extension: {e}")
            return False
            
    def uninstall_extension(self, extension_name: str) -> bool:
        """Uninstall an extension"""
        try:
            if extension_name in self.extensions:
                # Disable extension first
                self.disable_extension(extension_name)
                
                # Remove from extensions directory
                extension_path = self.extensions[extension_name]["path"]
                import shutil
                shutil.rmtree(extension_path)
                
                # Remove from extensions dict
                del self.extensions[extension_name]
                
                return True
        except Exception as e:
            print(f"Error uninstalling extension: {e}")
        return False
        
    def update_extension(self, extension_name: str) -> bool:
        """Update an extension"""
        # This would implement extension updating logic
        # For now, just return success
        return True
        
    def get_extension_commands(self, extension_name: str) -> List[Dict]:
        """Get commands provided by an extension"""
        commands = []
        if extension_name in self.extensions:
            try:
                module = self.extensions[extension_name]["module"]
                if hasattr(module, "get_commands"):
                    commands = module.get_commands()
            except Exception as e:
                print(f"Error getting extension commands: {e}")
        return commands
        
    def execute_extension_command(self, extension_name: str, command_name: str, *args, **kwargs):
        """Execute a command from an extension"""
        return self.call_extension_method(extension_name, "execute_command", command_name, *args, **kwargs)


class ExtensionUI(ttk.Frame):
    def __init__(self, parent, extension_manager: ExtensionManager):
        super().__init__(parent)
        self.extension_manager = extension_manager
        self.setup_ui()
        
    def setup_ui(self):
        """Setup extension UI"""
        # Extension list
        list_frame = ttk.LabelFrame(self, text="Extensions")
        list_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=2)
        
        # Treeview for extensions
        self.extensions_tree = ttk.Treeview(list_frame, columns=("version", "status"), show="tree headings")
        self.extensions_tree.heading("#0", text="Extension")
        self.extensions_tree.heading("version", text="Version")
        self.extensions_tree.heading("status", text="Status")
        self.extensions_tree.pack(fill=tk.BOTH, expand=True, padx=5, pady=2)
        
        # Buttons
        button_frame = ttk.Frame(self)
        button_frame.pack(fill=tk.X, padx=5, pady=2)
        
        ttk.Button(button_frame, text="Enable", command=self.enable_selected).pack(side=tk.LEFT, padx=2)
        ttk.Button(button_frame, text="Disable", command=self.disable_selected).pack(side=tk.LEFT, padx=2)
        ttk.Button(button_frame, text="Install", command=self.install_extension).pack(side=tk.LEFT, padx=2)
        ttk.Button(button_frame, text="Uninstall", command=self.uninstall_selected).pack(side=tk.LEFT, padx=2)
        ttk.Button(button_frame, text="Refresh", command=self.refresh_list).pack(side=tk.LEFT, padx=2)
        
        # Load extensions
        self.refresh_list()
        
    def refresh_list(self):
        """Refresh extension list"""
        # Clear existing items
        for item in self.extensions_tree.get_children():
            self.extensions_tree.delete(item)
            
        # Add extensions
        extensions = self.extension_manager.get_all_extensions()
        for name, info in extensions.items():
            status = "Enabled" if info["enabled"] else "Disabled"
            self.extensions_tree.insert("", "end", text=name, 
                                     values=(info["version"], status))
            
    def enable_selected(self):
        """Enable selected extension"""
        selection = self.extensions_tree.selection()
        if selection:
            extension_name = selection[0]
            if self.extension_manager.enable_extension(extension_name):
                self.refresh_list()
                messagebox.showinfo("Success", f"Enabled extension: {extension_name}")
            else:
                messagebox.showerror("Error", f"Could not enable extension: {extension_name}")
                
    def disable_selected(self):
        """Disable selected extension"""
        selection = self.extensions_tree.selection()
        if selection:
            extension_name = selection[0]
            if self.extension_manager.disable_extension(extension_name):
                self.refresh_list()
                messagebox.showinfo("Success", f"Disabled extension: {extension_name}")
            else:
                messagebox.showerror("Error", f"Could not disable extension: {extension_name}")
                
    def install_extension(self):
        """Install extension from file"""
        from tkinter import filedialog
        extension_path = filedialog.askdirectory(title="Select Extension Directory")
        if extension_path:
            if self.extension_manager.install_extension(extension_path):
                self.refresh_list()
                messagebox.showinfo("Success", "Extension installed successfully")
            else:
                messagebox.showerror("Error", "Could not install extension")
                
    def uninstall_selected(self):
        """Uninstall selected extension"""
        selection = self.extensions_tree.selection()
        if selection:
            extension_name = selection[0]
            if messagebox.askyesno("Confirm", f"Are you sure you want to uninstall {extension_name}?"):
                if self.extension_manager.uninstall_extension(extension_name):
                    self.refresh_list()
                    messagebox.showinfo("Success", f"Uninstalled extension: {extension_name}")
                else:
                    messagebox.showerror("Error", f"Could not uninstall extension: {extension_name}") 