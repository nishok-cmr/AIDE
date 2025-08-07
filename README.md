# Code Editor IDE with Gemini AI Integration

A modern, feature-rich code editor IDE built with Python and Tkinter, powered by Google Gemini AI for intelligent code generation and assistance.

## Features

### 🎨 Modern Interface
- **Dark/Light Themes**: Multiple color themes including dark, light, blue, and green
- **Syntax Highlighting**: Support for Python, JavaScript, HTML, CSS, and many more languages
- **Line Numbers**: Visual line numbering for easy navigation
- **Auto-indent**: Smart indentation for clean code structure
- **Multiple Tabs**: Work on multiple files simultaneously

### 🤖 AI-Powered Features
- **Code Generation**: Generate code from natural language descriptions
- **Code Explanation**: Get detailed explanations of existing code
- **Bug Fixing**: AI-powered bug detection and fixing
- **Code Optimization**: Optimize code for better performance
- **Comment Generation**: Add comprehensive comments to code
- **Gemini Integration**: Powered by Google's Gemini AI model

### 🛠️ Development Tools
- **Integrated Terminal**: Built-in terminal for command execution
- **Debugger**: Step-through debugging with breakpoints
- **File Explorer**: Visual file and folder management
- **Project Management**: Organize files into projects
- **Extensions System**: Plugin architecture for custom functionality

### 📁 File Management
- **Multiple File Types**: Support for Python, JavaScript, HTML, CSS, JSON, and more
- **Recent Files**: Quick access to recently opened files
- **Favorites**: Mark important files for quick access
- **Search & Replace**: Find and replace text functionality

### ⚙️ Customization
- **Settings Management**: Comprehensive settings system
- **Keyboard Shortcuts**: Customizable keyboard shortcuts
- **Theme Customization**: Create and import custom themes
- **Extension Support**: Install and manage extensions

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Step 1: Clone or Download
```bash
git clone <repository-url>
cd code-editor-ide
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Set up Gemini AI (Optional)
For AI features to work, you need a Gemini API key:

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create a new API key
3. Create a `.env` file in the project root:
```
GEMINI_API_KEY=your_api_key_here
```

### Step 4: Run the IDE
```bash
python main.py
```

## Usage

### Basic Operations
- **New File**: `Ctrl+N` or File → New File
- **Open File**: `Ctrl+O` or File → Open File
- **Save File**: `Ctrl+S` or File → Save
- **Save As**: `Ctrl+Shift+S` or File → Save As

### AI Features
1. **Generate Code**: Type a description in the AI panel and click "Generate Code"
2. **Explain Code**: Select code and click "Explain Code" for detailed explanations
3. **Fix Bugs**: Click "Fix Bugs" to automatically detect and fix issues
4. **Optimize Code**: Click "Optimize Code" for performance improvements

### Running Code
- **Run File**: `F5` or Run → Run File
- **Debug File**: `F6` or Run → Debug File
- **Stop Execution**: `Shift+F5` or Run → Stop

### Terminal Usage
- The integrated terminal supports all standard commands
- Use it to run scripts, install packages, or execute system commands
- Output is displayed in real-time

## File Structure

```
code-editor-ide/
├── main.py                 # Main application entry point
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── .env                   # Environment variables (create this)
├── settings.json          # User settings (auto-generated)
├── projects.json          # Project configurations (auto-generated)
├── src/                   # Source code modules
│   ├── __init__.py
│   ├── editor.py          # Code editor with syntax highlighting
│   ├── ai_integration.py  # Gemini AI integration
│   ├── file_manager.py    # File operations and explorer
│   ├── settings.py        # Settings management
│   ├── theme_manager.py   # Theme and styling
│   ├── project_manager.py # Project management
│   ├── debugger.py        # Debugging functionality
│   ├── terminal.py        # Integrated terminal
│   └── extensions.py      # Extension system
└── extensions/            # User extensions (auto-created)
```

## Configuration

### Settings
The IDE automatically creates a `settings.json` file with user preferences. You can modify:

- **Theme**: Choose from dark, light, blue, or green themes
- **Font**: Customize font family and size
- **AI Settings**: Configure Gemini AI parameters
- **Terminal Settings**: Customize terminal appearance
- **Keybindings**: Customize keyboard shortcuts

### Themes
The IDE comes with four built-in themes:
- **Dark**: High contrast dark theme (default)
- **Light**: Clean light theme
- **Blue**: GitHub-inspired dark theme
- **Green**: Classic terminal green theme

You can create custom themes by modifying the theme configurations in `src/theme_manager.py`.

## Extensions

The IDE supports a plugin architecture for extensions. Extensions are stored in the `extensions/` directory and can:

- Add new features
- Modify existing functionality
- Provide language-specific tools
- Integrate with external services

### Creating Extensions
1. Create a directory in `extensions/`
2. Add a `manifest.json` file with extension metadata
3. Create a `main.py` file with your extension code
4. The extension will be automatically loaded

Example extension structure:
```
extensions/my_extension/
├── manifest.json
└── main.py
```

## Troubleshooting

### Common Issues

**AI Features Not Working**
- Ensure you have a valid Gemini API key in `.env`
- Check your internet connection
- Verify the API key has proper permissions

**Terminal Not Working**
- Ensure Python is in your system PATH
- Check if the terminal has proper permissions
- Try running as administrator if needed

**Syntax Highlighting Issues**
- Make sure file extensions are recognized
- Check if the language is supported
- Try refreshing the editor

**Performance Issues**
- Close unnecessary tabs
- Disable unused extensions
- Reduce the number of open files

### Error Reporting
If you encounter issues:
1. Check the console output for error messages
2. Verify all dependencies are installed
3. Ensure Python version is 3.7 or higher
4. Check file permissions

## Contributing

We welcome contributions! Here's how you can help:

1. **Report Bugs**: Create an issue with detailed descriptions
2. **Feature Requests**: Suggest new features or improvements
3. **Code Contributions**: Submit pull requests with improvements
4. **Documentation**: Help improve documentation
5. **Extensions**: Create useful extensions

### Development Setup
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- **Google Gemini**: For providing the AI capabilities
- **Pygments**: For syntax highlighting
- **Tkinter**: For the GUI framework
- **Python Community**: For the excellent ecosystem

## Support

If you need help:
- Check the documentation
- Search existing issues
- Create a new issue with details
- Join our community discussions

---

**Happy Coding! 🚀**

Built with ❤️ using Python and powered by Google Gemini AI. 