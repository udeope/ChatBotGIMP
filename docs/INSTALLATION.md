# 📥 Installation Guide

This guide provides detailed installation instructions for GIMP AI Assistant.

## 📋 Prerequisites

- **GIMP**: 3.0.x or later
- **Python**: 3.8+ (usually comes with GIMP)
- **Internet connection**: Required for API communication
- **Google Gemini API key**: [Get one here](https://aistudio.google.com/)

## 🔧 Dependencies

Install the required Python library:

```bash
pip install requests
```

### Troubleshooting Dependencies

If `pip install requests` doesn't work:

#### System-wide Installation
```bash
sudo pip install requests
```

#### User Installation (Recommended)
```bash
pip install --user requests
```

#### Ensure Python 3
```bash
pip3 install requests
```

#### Windows with Python Launcher
```cmd
py -m pip install requests
```

## 🏗️ Installation Methods

### Method 1: Release Download (Recommended)

1. **Download** the latest release from [GitHub Releases](https://github.com/udeope/ChatBotGIMP/releases)
2. **Extract** the archive
3. **Follow** the platform-specific instructions below

### Method 2: Git Clone

```bash
git clone https://github.com/udeope/ChatBotGIMP.git
cd ChatBotGIMP
```

## 🖥️ Platform-Specific Installation

### Linux

#### Standard Installation
```bash
# Create plugin directory
mkdir -p ~/.config/GIMP/3.0/plug-ins/gimp-ai-assistant/

# Copy plugin file
cp gimp-ai-assistant.py ~/.config/GIMP/3.0/plug-ins/gimp-ai-assistant/

# Make executable
chmod +x ~/.config/GIMP/3.0/plug-ins/gimp-ai-assistant/gimp-ai-assistant.py
```

#### Development Installation (Symlink)
```bash
ln -s $(pwd)/gimp-ai-assistant.py ~/.config/GIMP/3.0/plug-ins/gimp-ai-assistant/gimp-ai-assistant.py
```

### Windows

#### Standard Installation
```cmd
md "%APPDATA%\GIMP\3.0\plug-ins\gimp-ai-assistant"
copy gimp-ai-assistant.py "%APPDATA%\GIMP\3.0\plug-ins\gimp-ai-assistant\"
```

#### Alternative Path (if above doesn't work)
```cmd
md "%USERPROFILE%\AppData\Roaming\GIMP\3.0\plug-ins\gimp-ai-assistant"
copy gimp-ai-assistant.py "%USERPROFILE%\AppData\Roaming\GIMP\3.0\plug-ins\gimp-ai-assistant\"
```

### macOS

#### Standard Installation
```bash
mkdir -p "~/Library/Application Support/GIMP/3.0/plug-ins/gimp-ai-assistant/"
cp gimp-ai-assistant.py "~/Library/Application Support/GIMP/3.0/plug-ins/gimp-ai-assistant/"
chmod +x "~/Library/Application Support/GIMP/3.0/plug-ins/gimp-ai-assistant/gimp-ai-assistant.py"
```

#### Development Installation (Symlink)
```bash
ln -s $(pwd)/gimp-ai-assistant.py "~/Library/Application Support/GIMP/3.0/plug-ins/gimp-ai-assistant/gimp-ai-assistant.py"
```

## 🔄 Final Steps

1. **Restart GIMP** completely
2. **Verify installation**: Go to `Filters > AI` - you should see "AI Assistant v2.0..."
3. **Configure API key**: Follow the [Configuration Guide](CONFIGURATION.md)

## 🔍 Troubleshooting

### Plugin Not Appearing in Menu

1. **Check file permissions** (Linux/macOS):
   ```bash
   chmod +x ~/.config/GIMP/3.0/plug-ins/gimp-ai-assistant/gimp-ai-assistant.py
   ```

2. **Verify Python path** in GIMP:
   - Go to `Edit > Preferences > Folders > Plug-ins`
   - Make sure the plugin directory is listed

3. **Check Python installation**:
   - GIMP needs Python 3.8+ with PyGObject
   - On some systems, you may need to install `python3-gi`

4. **Clear GIMP cache**:
   - Close GIMP
   - Delete or rename: `~/.config/GIMP/3.0/pluginrc`
   - Restart GIMP (will regenerate plugin cache)

### Permission Errors (Linux/macOS)

```bash
# Fix permissions
chmod +x ~/.config/GIMP/3.0/plug-ins/gimp-ai-assistant/gimp-ai-assistant.py

# If still having issues, try:
chown $USER:$USER ~/.config/GIMP/3.0/plug-ins/gimp-ai-assistant/gimp-ai-assistant.py
```

### Python Module Errors

If you get "Module not found" errors:

1. **Check Python version** GIMP is using:
   - Open GIMP Python console: `Filters > Python-Fu > Console`
   - Run: `import sys; print(sys.version)`

2. **Install requests for the correct Python**:
   ```bash
   # Find GIMP's Python
   which python3
   
   # Install for that specific Python
   /path/to/python3 -m pip install requests
   ```

### Windows-Specific Issues

1. **Python not found**:
   - Install Python from python.org
   - Make sure to check "Add Python to PATH"

2. **Permission denied**:
   - Run Command Prompt as Administrator
   - Or use PowerShell with appropriate permissions

## ✅ Verification

After installation, verify everything works:

1. **Open GIMP**
2. **Create or open an image**
3. **Go to `Filters > AI > AI Assistant v2.0...`**
4. **You should see the plugin interface**

If successful, proceed to [Configuration](CONFIGURATION.md) to set up your API key.

## 🆘 Getting Help

If you encounter issues:

1. Check our [FAQ](FAQ.md)
2. Search [existing issues](https://github.com/udeope/ChatBotGIMP/issues)
3. Create a [new issue](https://github.com/udeope/ChatBotGIMP/issues/new) with:
   - Your operating system
   - GIMP version
   - Python version
   - Error messages (if any)
   - Steps to reproduce the problem
