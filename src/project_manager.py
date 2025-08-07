"""
Project Manager Module
Handles project structure and workspace management
"""

import os
import json
import shutil
from typing import Dict, List, Optional
from datetime import datetime

class ProjectManager:
    def __init__(self):
        self.current_project = None
        self.projects = {}
        self.load_projects()
        
    def load_projects(self):
        """Load projects from file"""
        try:
            if os.path.exists("projects.json"):
                with open("projects.json", "r") as f:
                    self.projects = json.load(f)
        except Exception as e:
            print(f"Error loading projects: {e}")
            
    def save_projects(self):
        """Save projects to file"""
        try:
            with open("projects.json", "w") as f:
                json.dump(self.projects, f, indent=2)
        except Exception as e:
            print(f"Error saving projects: {e}")
            
    def create_project(self, name: str, path: str, project_type: str = "general") -> bool:
        """Create a new project"""
        try:
            if not os.path.exists(path):
                os.makedirs(path)
                
            project_config = {
                "name": name,
                "path": path,
                "type": project_type,
                "created": datetime.now().isoformat(),
                "last_modified": datetime.now().isoformat(),
                "files": [],
                "settings": {}
            }
            
            self.projects[name] = project_config
            self.save_projects()
            return True
        except Exception as e:
            print(f"Error creating project: {e}")
            return False
            
    def open_project(self, name: str) -> bool:
        """Open a project"""
        if name in self.projects:
            self.current_project = name
            return True
        return False
        
    def get_current_project(self) -> Optional[Dict]:
        """Get current project info"""
        if self.current_project:
            return self.projects.get(self.current_project)
        return None
        
    def get_project_files(self, project_name: str = None) -> List[str]:
        """Get files in project"""
        if project_name is None:
            project_name = self.current_project
            
        if project_name in self.projects:
            return self.projects[project_name].get("files", [])
        return []
        
    def add_file_to_project(self, file_path: str, project_name: str = None):
        """Add file to project"""
        if project_name is None:
            project_name = self.current_project
            
        if project_name in self.projects:
            files = self.projects[project_name].get("files", [])
            if file_path not in files:
                files.append(file_path)
                self.projects[project_name]["files"] = files
                self.projects[project_name]["last_modified"] = datetime.now().isoformat()
                self.save_projects()
                
    def remove_file_from_project(self, file_path: str, project_name: str = None):
        """Remove file from project"""
        if project_name is None:
            project_name = self.current_project
            
        if project_name in self.projects:
            files = self.projects[project_name].get("files", [])
            if file_path in files:
                files.remove(file_path)
                self.projects[project_name]["files"] = files
                self.projects[project_name]["last_modified"] = datetime.now().isoformat()
                self.save_projects()
                
    def get_all_projects(self) -> Dict[str, Dict]:
        """Get all projects"""
        return self.projects.copy()
        
    def delete_project(self, name: str) -> bool:
        """Delete a project"""
        try:
            if name in self.projects:
                del self.projects[name]
                self.save_projects()
                return True
        except Exception as e:
            print(f"Error deleting project: {e}")
        return False
        
    def close_project(self):
        """Close current project"""
        self.current_project = None 