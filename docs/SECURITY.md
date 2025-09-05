# 🔒 Security Guidelines for GIMP AI Chatbot

## 🔑 API Key Security

### 🚨 **CRITICAL: Protect Your API Key**

Your Google Gemini API key is **extremely sensitive** and should be treated like a password. **NEVER share it publicly or commit it to version control.**

### ✅ **Safe Practices**

#### **For Users:**
- 🔐 **Keep your API key private** - Never share it with anyone
- 🔄 **Rotate periodically** - Generate new API keys regularly  
- 📧 **Don't email or message** API keys
- 💻 **Use secure networks** when entering your API key
- 🗑️ **Delete old keys** from Google AI Studio when rotating

#### **For Developers:**
- 🚫 **Never hardcode API keys** in source code
- 📁 **Use .gitignore** to exclude config files
- 🔐 **Store locally only** - API keys are saved in user's GIMP config directory
- 🛡️ **Validate key format** before saving
- 📝 **Log securely** - Never log full API keys (use first 10 chars only)

### 🏗️ **How We Keep Your Keys Safe**

#### **Local Storage:**
```
Windows: %APPDATA%\GIMP\3.0\dream-prompter-config.json
Linux:   ~/.config/GIMP/3.0/dream-prompter-config.json  
macOS:   ~/Library/Application Support/GIMP/3.0/dream-prompter-config.json
```

#### **File Permissions:**
- **Unix systems**: Configuration files are set to `600` (owner read/write only)
- **Windows**: Stored in user's protected AppData directory
- **Never transmitted** except directly to Google's Gemini API

#### **Code Security:**
- ✅ **Encrypted transmission** - HTTPS only to Google API
- ✅ **No logging** of full API keys
- ✅ **Memory cleanup** - Keys not stored in memory longer than needed
- ✅ **Input validation** - Keys validated before use
- ✅ **Error handling** - Secure error messages without key exposure

### 🔧 **API Key Management**

#### **Getting Your API Key:**
1. Visit [Google AI Studio](https://aistudio.google.com/)
2. Create or select a project
3. Navigate to "API Keys"
4. Click "Create API Key"
5. **Copy immediately** - you won't see it again!
6. **Paste into GIMP AI Assistant** when prompted

#### **Key Format:**
- Starts with `AIza`
- Approximately 39 characters long
- Contains letters, numbers, hyphens, and underscores

#### **Revoking Keys:**
If your API key is compromised:
1. Go to [Google AI Studio](https://aistudio.google.com/)
2. Find your API key in the list
3. Click "Delete" or "Revoke"
4. Generate a new key immediately
5. Update the key in GIMP AI Assistant

### 🚫 **What NOT to Do**

❌ **Don't share on:**
- GitHub repositories
- Stack Overflow questions
- Discord/Slack messages  
- Email or chat
- Screenshots or videos
- Public forums or wikis

❌ **Don't store in:**
- Public cloud storage
- Version control systems
- Shared configuration files
- Browser bookmarks with keys
- Unsecured documents

### 🛡️ **Google API Security**

#### **Usage Monitoring:**
- Monitor your API usage in Google Cloud Console
- Set up billing alerts to detect unusual activity
- Review API logs for suspicious requests

#### **Rate Limits:**
- Free tier has generous limits for personal use
- Paid tiers offer higher quotas
- Rate limiting prevents abuse

#### **Quota Management:**
- Set daily/monthly spending limits
- Monitor usage patterns
- Adjust quotas based on needs

### 📋 **Security Checklist**

Before using the plugin:
- [ ] ✅ Generated API key from official Google AI Studio
- [ ] ✅ Confirmed key format (starts with "AIza")
- [ ] ✅ Verified key works with simple test
- [ ] ✅ Set up billing alerts in Google Cloud Console
- [ ] ✅ Read and understood Google's API Terms of Service

When sharing or collaborating:
- [ ] ✅ Shared plugin code without API keys
- [ ] ✅ Used config.example.json template
- [ ] ✅ Verified .gitignore excludes config files
- [ ] ✅ Reminded collaborators to get their own keys

### 🆘 **If Your Key is Compromised**

**Immediate Actions:**
1. 🚨 **Revoke the key immediately** in Google AI Studio
2. 🔄 **Generate a new key**
3. 🔍 **Check usage logs** for unauthorized activity
4. 💳 **Review billing** for unexpected charges
5. 🔧 **Update the new key** in GIMP AI Assistant
6. 📧 **Contact Google Support** if you see unauthorized usage

### 🔗 **Resources**

- [Google AI Studio](https://aistudio.google.com/) - Manage API keys
- [Google Cloud Console](https://console.cloud.google.com/) - Monitor usage
- [Gemini API Documentation](https://ai.google.dev/docs) - Official docs
- [Google Cloud Security Best Practices](https://cloud.google.com/security/best-practices)

### 📞 **Getting Help**

If you have security concerns:
1. 🔍 **Check this guide** first
2. 📖 **Read the README** for setup instructions  
3. 🐛 **Open an issue** on GitHub (without sharing your API key!)
4. 📧 **Contact the maintainers** for private security issues

---

**Remember: When in doubt, treat your API key like your bank password. Better safe than sorry!** 🔐✨
