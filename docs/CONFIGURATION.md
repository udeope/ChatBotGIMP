# ⚙️ Configuration Guide

This guide explains how to configure GIMP AI Assistant after installation.

## 🔑 Getting Your Google Gemini API Key

### Step 1: Visit Google AI Studio

1. Go to [Google AI Studio](https://aistudio.google.com/)
2. Sign in with your Google account

### Step 2: Create API Key

1. Click **"Get API key"** in the top right corner
2. Click **"Create API key"**
3. Choose **"Create API key in new project"** (recommended)
4. Your API key will be generated (starts with "AIza...")

### Step 3: Copy API Key

⚠️ **Important**: Copy and save your API key immediately. For security reasons, you won't be able to see it again.

## 🚀 Initial Setup in GIMP

### Step 1: Open the Plugin

1. **Open GIMP**
2. **Create or open an image** (required for plugin access)
3. **Go to** `Filters > AI > AI Assistant v2.0...`

### Step 2: Configure API Key

1. **Click** the "🔧 Configure API Key..." button
2. **Follow the instructions** in the modal dialog
3. **Paste your API key** in the text field
4. **Click "💾 Save"** to store the key securely

### Step 3: Select AI Model

Choose the AI model that best fits your needs:

- **🚀 Gemini 2.0 Flash (Experimental)** - Fastest responses, recommended for daily use
- **⚡ Gemini 1.5 Flash** - Fast and reliable, good for general assistance
- **🧠 Gemini 1.5 Pro** - More powerful reasoning, better for complex questions
- **🎯 Gemini 1.0 Pro** - Stable and consistent performance

### Step 4: Start Using

Once configured, you can immediately start asking questions about GIMP!

## 🎛️ Model Selection Guide

### For Daily Use
**Recommended**: Gemini 2.0 Flash (Experimental) or 1.5 Flash
- Fast responses
- Good for general GIMP questions
- Efficient API usage

### For Complex Tasks
**Recommended**: Gemini 1.5 Pro
- Better reasoning capabilities
- More detailed explanations
- Better for workflow planning

### For Maximum Stability
**Recommended**: Gemini 1.0 Pro
- Proven stable performance
- Consistent responses
- Good balance of speed and quality

## 🔒 Security & Privacy Settings

### Local Storage

Your configuration is stored locally at:

- **Linux**: `~/.config/GIMP/3.0/gimp-ai-assistant-config.json`
- **Windows**: `%APPDATA%\GIMP\3.0\gimp-ai-assistant-config.json`
- **macOS**: `~/Library/Application Support/GIMP/3.0/gimp-ai-assistant-config.json`

### File Permissions

The configuration file is automatically secured:
- **Linux/macOS**: `600` permissions (owner read/write only)
- **Windows**: Standard user file permissions

### What's Stored

The configuration file contains:
```json
{
  "api_key": "your-api-key-here",
  "model": "gemini-2.0-flash-exp"
}
```

## 🔄 Changing Configuration

### Update API Key

1. **Click** "🔧 Configure API Key..." anytime
2. **Enter new API key**
3. **Click "💾 Save"**

### Change AI Model

1. **Select different model** from dropdown
2. **Configuration saves automatically**
3. **Next responses** will use the new model

## 💰 Cost Management

### Free Tier Limits

Google Gemini offers generous free tier:
- **Rate limits**: 15 requests per minute, 1,500 requests per day
- **Token limits**: Varies by model
- **No credit card required** for basic usage

### Monitor Usage

1. Visit [Google AI Studio](https://aistudio.google.com/)
2. Go to your **API keys** section
3. **Monitor usage** and rate limits

### Optimize API Usage

- Use **Gemini 2.0 Flash** for routine questions (most efficient)
- Use **Gemini 1.5 Pro** only for complex tasks
- Clear chat history periodically to reset context

## 🛠️ Advanced Configuration

### Manual Configuration

If needed, you can manually edit the configuration file:

```bash
# Linux/macOS
nano ~/.config/GIMP/3.0/gimp-ai-assistant-config.json

# Windows (in PowerShell)
notepad "$env:APPDATA\GIMP\3.0\gimp-ai-assistant-config.json"
```

### Reset Configuration

To reset configuration:

```bash
# Linux/macOS
rm ~/.config/GIMP/3.0/gimp-ai-assistant-config.json

# Windows (in PowerShell)
Remove-Item "$env:APPDATA\GIMP\3.0\gimp-ai-assistant-config.json"
```

Then restart GIMP and reconfigure.

## 🔍 Troubleshooting Configuration

### API Key Validation Errors

**Error**: "Invalid Google API key format"
- **Solution**: API key must start with "AIza" and be at least 35 characters

**Error**: "API key appears to be too short"
- **Solution**: Copy the complete API key from Google AI Studio

### Connection Errors

**Error**: "Network Error" or "Connection timeout"
- **Check internet connection**
- **Verify firewall settings**
- **Try different network** (some corporate networks block API calls)

### Permission Errors

**Error**: "Error saving API key"
- **Linux/macOS**: Check write permissions on config directory
  ```bash
  chmod 755 ~/.config/GIMP/3.0/
  ```
- **Windows**: Run GIMP as administrator (temporarily)

### Model Selection Issues

**Error**: Model dropdown not working
- **Restart GIMP** after API key configuration
- **Check that API key is valid** first
- **Try different model** manually

## 📞 Getting Help

If configuration issues persist:

1. **Check our** [FAQ](FAQ.md)
2. **Search** [existing issues](https://github.com/udeope/ChatBotGIMP/issues)
3. **Create new issue** with:
   - Configuration steps attempted
   - Error messages (remove API key!)
   - Operating system details
   - GIMP version

---

**🎉 Once configured, you're ready to get intelligent GIMP assistance!**
