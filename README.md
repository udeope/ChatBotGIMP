# 🤖 GIMP AI Assistant

**AI-powered chatbot specialized in GIMP assistance with model selection and professional configuration**

[![GitHub release](https://img.shields.io/github/release/udeope/ChatBotGIMP.svg)](https://github.com/udeope/ChatBotGIMP/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GIMP Version](https://img.shields.io/badge/GIMP-3.0+-blue.svg)](https://www.gimp.org/)
[![Python](https://img.shields.io/badge/Python-3.8+-green.svg)](https://www.python.org/)

GIMP AI Assistant brings Google's Gemini AI capabilities directly into GIMP for intelligent image editing guidance and support.

## ✨ Features

### 🎯 **AI Model Selection**
- **🚀 Gemini 2.0 Flash (Experimental)** - Fastest and most efficient
- **⚡ Gemini 1.5 Flash** - Fast responses, good for general use
- **🧠 Gemini 1.5 Pro** - More powerful, better reasoning
- **🎯 Gemini 1.0 Pro** - Stable and reliable model

### 🔑 **Professional API Configuration**
- **Modal setup dialog** - Clean, professional configuration experience
- **Real-time validation** - Instant feedback on API key format
- **Secure local storage** - Keys stored safely on your computer
- **Show/hide toggle** - Privacy protection during setup

### 🤖 **GIMP-Specialized Intelligence**
- **Expert knowledge** - Comprehensive understanding of GIMP tools and workflows
- **Context awareness** - Knows about your current image, layers, and project
- **Step-by-step guidance** - Clear, actionable instructions with shortcuts
- **Multi-language support** - Responds in your preferred language

### 🎨 **Intelligent Assistance**
- **Tool recommendations** - Suggests the best tools for your specific task
- **Workflow optimization** - Efficient techniques and best practices
- **Troubleshooting help** - Solutions for common GIMP issues
- **Creative guidance** - Tips for artistic and technical challenges

### 🚀 **Professional Interface**
- **Modern UI design** - Clean, intuitive interface integrated with GIMP
- **Quick action buttons** - Common questions at your fingertips
- **Chat history** - Persistent conversation with timestamps
- **Keyboard shortcuts** - Ctrl+Enter to send messages quickly

## 📋 Requirements

- **GIMP**: 3.0.x
- **Python**: 3.8+
- **Google Gemini API key** (free tier available)

### Install Python Dependencies

```bash
pip install requests
```

## 🚀 Quick Install

### Download Latest Release

Download the latest release from [GitHub Releases](../../releases)

### Extract and Install

Extract the release and move to your GIMP plugins folder:

#### **Linux**
```bash
# Create plugin directory
mkdir -p ~/.config/GIMP/3.0/plug-ins/gimp-ai-assistant/

# Copy plugin file
cp gimp-ai-assistant.py ~/.config/GIMP/3.0/plug-ins/gimp-ai-assistant/

# Make executable
chmod +x ~/.config/GIMP/3.0/plug-ins/gimp-ai-assistant/gimp-ai-assistant.py
```

#### **Windows**
```cmd
md "%APPDATA%\GIMP\3.0\plug-ins\gimp-ai-assistant"
copy gimp-ai-assistant.py "%APPDATA%\GIMP\3.0\plug-ins\gimp-ai-assistant\"
```

#### **macOS**
```bash
mkdir -p "~/Library/Application Support/GIMP/3.0/plug-ins/gimp-ai-assistant/"
cp gimp-ai-assistant.py "~/Library/Application Support/GIMP/3.0/plug-ins/gimp-ai-assistant/"
chmod +x "~/Library/Application Support/GIMP/3.0/plug-ins/gimp-ai-assistant/gimp-ai-assistant.py"
```

### Restart GIMP

Restart GIMP to load the plugin.

## 🔑 Getting Your API Key

**Important**: Google Gemini offers a generous free tier perfect for getting started.

1. Visit [Google AI Studio](https://aistudio.google.com/)
2. Sign in with your Google account
3. Click "Get API key" and create a new key
4. Copy the API key (starts with "AIza...")

## 🎯 Usage

### **First-time Setup**
1. **Open GIMP** and go to `Filters > AI > AI Assistant v2.0...`
2. **Click "🔧 Configure API Key..."** to open the configuration modal
3. **Follow the instructions** in the modal to get your API key
4. **Select your preferred AI model** from the dropdown
5. **Start chatting!**

### **Example Questions**
- "How do I remove the background from an image?"
- "What tool should I use for photo retouching?"
- "How do I apply a gaussian blur effect?"
- "How do layer masks work in GIMP?"
- "What's the best workflow for color correction?"
- "How do I create a vintage photo effect?"

### **Model Selection Guide**
- **For daily use**: Gemini 2.0 Flash (Experimental) or 1.5 Flash
- **For complex tasks**: Gemini 1.5 Pro
- **For maximum stability**: Gemini 1.0 Pro

## 📸 Screenshots

*Coming soon - screenshots of the interface and features*

## 🛡️ Security & Privacy

### **Local Storage Only**
- API keys stored locally on your computer
- No data sent to third parties (except Google Gemini API)
- Configuration files protected with appropriate permissions

### **Safe API Usage**
- Keys validated before use
- No logging of sensitive information
- Secure HTTPS communication with Google's servers

Configuration stored at:
- **Linux**: `~/.config/GIMP/3.0/gimp-ai-assistant-config.json`
- **Windows**: `%APPDATA%\GIMP\3.0\gimp-ai-assistant-config.json`
- **macOS**: `~/Library/Application Support/GIMP/3.0/gimp-ai-assistant-config.json`

## 🛠️ Development

### Development Setup

```bash
git clone https://github.com/udeope/ChatBotGIMP.git
cd ChatBotGIMP
pip install requests

# Create symlink for development (Linux/macOS)
ln -s $(pwd)/gimp-ai-assistant.py ~/.config/GIMP/3.0/plug-ins/gimp-ai-assistant/gimp-ai-assistant.py
```

### Python Dependencies

**Note**: Use the same Python that GIMP uses. If `pip install requests` doesn't work:

```bash
# System-wide installation
sudo pip install requests

# User installation (recommended)
pip install --user requests

# Ensure Python 3
pip3 install requests
```

## 📝 Changelog

See [CHANGELOG.md](CHANGELOG.md) for version history and changes.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built for GIMP 3.0+
- Powered by Google Gemini AI
- Inspired by the GIMP community's need for intelligent assistance

## 📞 Support

If you encounter issues:

1. Check the [documentation](docs/)
2. Search [existing issues](../../issues)
3. Create a [new issue](../../issues/new) with detailed information

---

**⭐ If this plugin helps you, please consider giving it a star!**
