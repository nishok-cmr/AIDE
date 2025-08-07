"""
File Manager Module
Handles file operations, file explorer, and project management
"""

import os
import shutil
import json
from typing import List, Dict, Optional
from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox, filedialog

class FileManager:
    def __init__(self):
        self.current_directory = os.getcwd()
        self.recent_files = []
        self.favorites = []
        self.load_settings()
        
    def load_settings(self):
        """Load file manager settings"""
        try:
            if os.path.exists("file_manager_settings.json"):
                with open("file_manager_settings.json", "r") as f:
                    data = json.load(f)
                    self.recent_files = data.get("recent_files", [])
                    self.favorites = data.get("favorites", [])
        except Exception as e:
            print(f"Error loading file manager settings: {e}")
            
    def save_settings(self):
        """Save file manager settings"""
        try:
            data = {
                "recent_files": self.recent_files,
                "favorites": self.favorites
            }
            with open("file_manager_settings.json", "w") as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Error saving file manager settings: {e}")
            
    def get_file_tree(self, directory: str = None) -> Dict:
        """Get file tree structure"""
        if directory is None:
            directory = self.current_directory
            
        tree = {
            "name": os.path.basename(directory),
            "path": directory,
            "type": "directory",
            "children": []
        }
        
        try:
            for item in os.listdir(directory):
                item_path = os.path.join(directory, item)
                
                if os.path.isdir(item_path):
                    # Skip hidden directories and common build directories
                    if not item.startswith('.') and item not in ['__pycache__', 'node_modules', '.git', 'build', 'dist']:
                        child = self.get_file_tree(item_path)
                        tree["children"].append(child)
                else:
                    # Only include common file types
                    if self.is_supported_file(item):
                        tree["children"].append({
                            "name": item,
                            "path": item_path,
                            "type": "file",
                            "size": os.path.getsize(item_path),
                            "modified": datetime.fromtimestamp(os.path.getmtime(item_path))
                        })
        except PermissionError:
            pass
            
        return tree
        
    def is_supported_file(self, filename: str) -> bool:
        """Check if file type is supported"""
        supported_extensions = {
            '.py', '.js', '.html', '.css', '.json', '.xml', '.txt', '.md',
            '.java', '.cpp', '.c', '.h', '.php', '.rb', '.go', '.rs',
            '.swift', '.kt', '.scala', '.sql', '.sh', '.yaml', '.yml',
            '.toml', '.ini', '.conf', '.config', '.bat', '.ps1'
        }
        
        ext = os.path.splitext(filename)[1].lower()
        return ext in supported_extensions
        
    def open_file(self, file_path: str) -> Optional[str]:
        """Open and read file content"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            # Add to recent files
            self.add_recent_file(file_path)
            
            return content
        except Exception as e:
            print(f"Error opening file {file_path}: {e}")
            return None
            
    def save_file(self, file_path: str, content: str) -> bool:
        """Save content to file"""
        try:
            # Create directory if it doesn't exist
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
                
            return True
        except Exception as e:
            print(f"Error saving file {file_path}: {e}")
            return False
            
    def create_file(self, file_path: str, content: str = "") -> bool:
        """Create a new file"""
        try:
            if os.path.exists(file_path):
                return False
                
            return self.save_file(file_path, content)
        except Exception as e:
            print(f"Error creating file {file_path}: {e}")
            return False
            
    def delete_file(self, file_path: str) -> bool:
        """Delete a file"""
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
                return True
            return False
        except Exception as e:
            print(f"Error deleting file {file_path}: {e}")
            return False
            
    def create_directory(self, dir_path: str) -> bool:
        """Create a new directory"""
        try:
            os.makedirs(dir_path, exist_ok=True)
            return True
        except Exception as e:
            print(f"Error creating directory {dir_path}: {e}")
            return False
            
    def delete_directory(self, dir_path: str) -> bool:
        """Delete a directory and its contents"""
        try:
            if os.path.exists(dir_path):
                shutil.rmtree(dir_path)
                return True
            return False
        except Exception as e:
            print(f"Error deleting directory {dir_path}: {e}")
            return False
            
    def copy_file(self, source: str, destination: str) -> bool:
        """Copy a file"""
        try:
            shutil.copy2(source, destination)
            return True
        except Exception as e:
            print(f"Error copying file {source}: {e}")
            return False
            
    def move_file(self, source: str, destination: str) -> bool:
        """Move a file"""
        try:
            shutil.move(source, destination)
            return True
        except Exception as e:
            print(f"Error moving file {source}: {e}")
            return False
            
    def get_file_info(self, file_path: str) -> Dict:
        """Get detailed file information"""
        try:
            stat = os.stat(file_path)
            return {
                "name": os.path.basename(file_path),
                "path": file_path,
                "size": stat.st_size,
                "created": datetime.fromtimestamp(stat.st_ctime),
                "modified": datetime.fromtimestamp(stat.st_mtime),
                "accessed": datetime.fromtimestamp(stat.st_atime),
                "is_directory": os.path.isdir(file_path),
                "extension": os.path.splitext(file_path)[1]
            }
        except Exception as e:
            print(f"Error getting file info {file_path}: {e}")
            return {}
            
    def search_files(self, directory: str, pattern: str, recursive: bool = True) -> List[str]:
        """Search for files matching pattern"""
        results = []
        
        try:
            for root, dirs, files in os.walk(directory):
                for file in files:
                    if pattern.lower() in file.lower():
                        results.append(os.path.join(root, file))
                        
                if not recursive:
                    break
        except Exception as e:
            print(f"Error searching files: {e}")
            
        return results
        
    def add_recent_file(self, file_path: str):
        """Add file to recent files list"""
        if file_path in self.recent_files:
            self.recent_files.remove(file_path)
        self.recent_files.insert(0, file_path)
        
        # Keep only last 20 files
        self.recent_files = self.recent_files[:20]
        
    def add_favorite(self, file_path: str):
        """Add file to favorites"""
        if file_path not in self.favorites:
            self.favorites.append(file_path)
            
    def remove_favorite(self, file_path: str):
        """Remove file from favorites"""
        if file_path in self.favorites:
            self.favorites.remove(file_path)
            
    def get_recent_files(self) -> List[str]:
        """Get list of recent files"""
        return self.recent_files
        
    def get_favorites(self) -> List[str]:
        """Get list of favorite files"""
        return self.favorites
        
    def change_directory(self, new_directory: str):
        """Change current directory"""
        if os.path.exists(new_directory) and os.path.isdir(new_directory):
            self.current_directory = new_directory
            return True
        return False
        
    def get_current_directory(self) -> str:
        """Get current directory"""
        return self.current_directory


class FileExplorer(ttk.Frame):
    def __init__(self, parent, file_manager: FileManager):
        super().__init__(parent)
        self.file_manager = file_manager
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the file explorer UI"""
        # Toolbar
        toolbar = ttk.Frame(self)
        toolbar.pack(fill=tk.X, padx=5, pady=2)
        
        ttk.Button(toolbar, text="Refresh", command=self.refresh_tree).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="New File", command=self.create_new_file).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="New Folder", command=self.create_new_folder).pack(side=tk.LEFT, padx=2)
        
        # Treeview
        self.tree = ttk.Treeview(self, show="tree")
        self.tree.pack(fill=tk.BOTH, expand=True, padx=5, pady=2)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(self, orient=tk.VERTICAL, command=self.tree.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Bind events
        self.tree.bind("<Double-1>", self.on_double_click)
        self.tree.bind("<Button-3>", self.show_context_menu)
        
        # Populate tree
        self.refresh_tree()
        
    def refresh_tree(self):
        """Refresh the file tree"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        # Get file tree
        tree_data = self.file_manager.get_file_tree()
        self.populate_tree(tree_data)
        
    def populate_tree(self, node: Dict, parent=""):
        """Populate tree with file data"""
        if node["type"] == "directory":
            item = self.tree.insert(parent, "end", text=node["name"], 
                                  values=(node["path"], "directory"))
            
            for child in node["children"]:
                self.populate_tree(child, item)
        else:
            self.tree.insert(parent, "end", text=node["name"], 
                           values=(node["path"], "file"))
                           
    def on_double_click(self, event):
        """Handle double click on tree item"""
        item = self.tree.selection()[0]
        item_type = self.tree.item(item, "values")[1]
        file_path = self.tree.item(item, "values")[0]
        
        if item_type == "file":
            # Open file
            self.open_file(file_path)
        elif item_type == "directory":
            # Expand/collapse directory
            if self.tree.item(item, "open"):
                self.tree.item(item, open=False)
            else:
                self.tree.item(item, open=True)
                
    def open_file(self, file_path: str):
        """Open file in editor"""
        # This will be handled by the main application
        pass
        
    def create_new_file(self):
        """Create a new file"""
        file_path = filedialog.asksaveasfilename(
            title="Create New File",
            defaultextension=".py",
            filetypes=[
                ("Python Files", "*.py"),
                ("JavaScript Files", "*.js"),
                ("HTML Files", "*.html"),
                ("CSS Files", "*.css"),
                ("Text Files", "*.txt"),
                ("All Files", "*.*")
            ]
        )
        
        if file_path:
            if self.file_manager.create_file(file_path):
                self.refresh_tree()
                messagebox.showinfo("Success", f"Created file: {file_path}")
            else:
                messagebox.showerror("Error", f"Could not create file: {file_path}")
                
    def create_new_folder(self):
        """Create a new folder"""
        folder_path = filedialog.askdirectory(title="Select parent directory")
        if folder_path:
            folder_name = tk.simpledialog.askstring("New Folder", "Enter folder name:")
            if folder_name:
                new_folder_path = os.path.join(folder_path, folder_name)
                if self.file_manager.create_directory(new_folder_path):
                    self.refresh_tree()
                    messagebox.showinfo("Success", f"Created folder: {new_folder_path}")
                else:
                    messagebox.showerror("Error", f"Could not create folder: {new_folder_path}")
                    
    def show_context_menu(self, event):
        """Show context menu for file operations"""
        item = self.tree.identify_row(event.y)
        if item:
            self.tree.selection_set(item)
            
            menu = tk.Menu(self, tearoff=0)
            menu.add_command(label="Open", command=lambda: self.open_selected_file())
            menu.add_command(label="Rename", command=lambda: self.rename_file())
            menu.add_command(label="Delete", command=lambda: self.delete_file())
            menu.add_separator()
            menu.add_command(label="Copy Path", command=lambda: self.copy_file_path())
            
            menu.tk_popup(event.x_root, event.y_root)
            
    def open_selected_file(self):
        """Open the selected file"""
        selection = self.tree.selection()
        if selection:
            item = selection[0]
            file_path = self.tree.item(item, "values")[0]
            self.open_file(file_path)
            
    def rename_file(self):
        """Rename the selected file"""
        selection = self.tree.selection()
        if selection:
            item = selection[0]
            old_path = self.tree.item(item, "values")[0]
            old_name = self.tree.item(item, "text")
            
            new_name = tk.simpledialog.askstring("Rename", "Enter new name:", initialvalue=old_name)
            if new_name:
                new_path = os.path.join(os.path.dirname(old_path), new_name)
                if self.file_manager.move_file(old_path, new_path):
                    self.refresh_tree()
                    messagebox.showinfo("Success", f"Renamed to: {new_name}")
                else:
                    messagebox.showerror("Error", f"Could not rename file")
                    
    def delete_file(self):
        """Delete the selected file"""
        selection = self.tree.selection()
        if selection:
            item = selection[0]
            file_path = self.tree.item(item, "values")[0]
            item_type = self.tree.item(item, "values")[1]
            
            if messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete {os.path.basename(file_path)}?"):
                if item_type == "file":
                    success = self.file_manager.delete_file(file_path)
                else:
                    success = self.file_manager.delete_directory(file_path)
                    
                if success:
                    self.refresh_tree()
                    messagebox.showinfo("Success", "File deleted successfully")
                else:
                    messagebox.showerror("Error", "Could not delete file")
                    
    def copy_file_path(self):
        """Copy file path to clipboard"""
        selection = self.tree.selection()
        if selection:
            item = selection[0]
            file_path = self.tree.item(item, "values")[0]
            self.clipboard_clear()
            self.clipboard_append(file_path)
            messagebox.showinfo("Success", "File path copied to clipboard") 