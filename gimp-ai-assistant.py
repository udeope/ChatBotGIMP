#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
GIMP AI Assistant - Version 2.0
AI-powered chatbot with model selector and modal API key configuration
"""

import gi
gi.require_version('Gtk', '3.0')
gi.require_version('Gimp', '3.0')
gi.require_version('GimpUi', '3.0')
gi.require_version('GLib', '2.0')
gi.require_version('Gdk', '3.0')

import sys
from gi.repository import Gtk, GimpUi, Gimp, GLib, Pango, GObject, Gdk
import threading
import time
import os
import json
import platform
from datetime import datetime

# Try to import requests
try:
    import requests
    HAS_REQUESTS = True
except ImportError:
    HAS_REQUESTS = False

def get_config_file():
    """Get path to config file in GIMP's user directory"""
    system = platform.system()

    if system == "Windows":
        appdata = os.environ.get('APPDATA')
        if not appdata:
            appdata = os.path.expanduser("~\\AppData\\Roaming")
        gimp_dir = os.path.join(appdata, 'GIMP', '3.0')
    elif system == "Darwin":
        home = os.path.expanduser("~")
        gimp_dir = os.path.join(home, 'Library', 'Application Support', 'GIMP', '3.0')
    else:
        gimp_dir = os.path.join(os.path.expanduser("~"), '.config', 'GIMP', '3.0')

    try:
        os.makedirs(gimp_dir, exist_ok=True)
    except (OSError, PermissionError) as e:
        print(f"Warning: Could not create config directory {gimp_dir}: {e}")

    return os.path.join(gimp_dir, "gimp-ai-assistant-config.json")

def validate_api_key(api_key):
    """Validate API key format"""
    if not api_key:
        return False, "API key cannot be empty"
    
    if not api_key.startswith("AIza"):
        return False, "Invalid Google API key format (should start with 'AIza')"
    
    if len(api_key) < 35:
        return False, "API key appears to be too short"
        
    return True, "API key format looks valid"

def save_config(api_key, model):
    """Save configuration to config file"""
    try:
        config = {"api_key": api_key, "model": model}
        config_file = get_config_file()
        
        with open(config_file, 'w') as f:
            json.dump(config, f, indent=2)
            
        if platform.system() != "Windows":
            os.chmod(config_file, 0o600)
            
        return True
    except Exception as e:
        print(f"Error saving config: {e}")
        return False

def load_config():
    """Load configuration from config file"""
    try:
        config_file = get_config_file()
        if os.path.exists(config_file):
            with open(config_file, 'r') as f:
                config = json.load(f)
                return config.get("api_key", ""), config.get("model", "gemini-2.0-flash-exp")
    except Exception as e:
        print(f"Error loading config: {e}")
    return "", "gemini-2.0-flash-exp"

class APIKeyModal(Gtk.Dialog):
    """Modal dialog for API key configuration"""
    
    def __init__(self, parent, current_key=""):
        super().__init__(
            title="🔑 Configure Google Gemini API Key", 
            parent=parent,
            flags=Gtk.DialogFlags.MODAL | Gtk.DialogFlags.DESTROY_WITH_PARENT,
        )
        
        self.set_default_size(500, 280)
        self.set_resizable(False)
        
        # Add action buttons
        self.add_button("❌ Cancel", Gtk.ResponseType.CANCEL)
        self.add_button("💾 Save", Gtk.ResponseType.OK)
        
        self.current_key = current_key
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the modal UI"""
        content_area = self.get_content_area()
        content_area.set_spacing(15)
        content_area.set_border_width(20)
        
        # Header
        title_label = Gtk.Label()
        title_label.set_markup('<span size="large" weight="bold">🔑 Google Gemini API Configuration</span>')
        title_label.set_halign(Gtk.Align.CENTER)
        content_area.pack_start(title_label, False, False, 0)
        
        # Instructions
        instructions = Gtk.Label()
        instructions.set_markup('''<b>📋 Instructions:</b>
1. Visit <a href="https://aistudio.google.com/">Google AI Studio</a>
2. Sign in with your Google account
3. Click "Get API key" and create a new key
4. Copy and paste the key below
5. Click "💾 Save" to store securely''')
        instructions.set_use_markup(True)
        instructions.set_line_wrap(True)
        instructions.set_halign(Gtk.Align.START)
        content_area.pack_start(instructions, False, False, 0)
        
        # API Key section
        api_frame = Gtk.Frame()
        api_frame.set_label("🔐 API Key")
        
        api_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        api_box.set_border_width(15)
        
        # API key input with show/hide
        input_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        
        self.api_entry = Gtk.Entry()
        self.api_entry.set_placeholder_text("Paste your Google Gemini API key here (starts with 'AIza...')")
        self.api_entry.set_visibility(False)
        self.api_entry.set_input_purpose(Gtk.InputPurpose.PASSWORD)
        self.api_entry.connect("changed", self.on_api_key_changed)
        if self.current_key:
            self.api_entry.set_text(self.current_key)
        input_box.pack_start(self.api_entry, True, True, 0)
        
        # Show/Hide button
        self.show_hide_btn = Gtk.Button(label="👁️")
        self.show_hide_btn.set_tooltip_text("Show/Hide API key")
        self.show_hide_btn.connect("clicked", self.toggle_api_visibility)
        self.show_hide_btn.set_size_request(45, -1)
        input_box.pack_start(self.show_hide_btn, False, False, 0)
        
        api_box.pack_start(input_box, False, False, 0)
        
        # Validation status
        self.status_label = Gtk.Label()
        self.status_label.set_halign(Gtk.Align.CENTER)
        api_box.pack_start(self.status_label, False, False, 0)
        
        api_frame.add(api_box)
        content_area.pack_start(api_frame, False, False, 0)
        
        # Security info
        security_label = Gtk.Label()
        security_label.set_markup('<small><i>🔒 Your API key is stored locally on your computer and never shared.</i></small>')
        security_label.set_halign(Gtk.Align.CENTER)
        security_label.get_style_context().add_class("dim-label")
        content_area.pack_start(security_label, False, False, 0)
        
        # Initial validation
        if self.current_key:
            self.on_api_key_changed(self.api_entry)
        
        self.show_all()
        
    def on_api_key_changed(self, entry):
        """Validate API key as user types"""
        api_key = entry.get_text().strip()
        
        if not api_key:
            self.status_label.set_text("")
            return
            
        is_valid, message = validate_api_key(api_key)
        
        if is_valid:
            self.status_label.set_markup(f'<span color="green">✅ {message}</span>')
        else:
            self.status_label.set_markup(f'<span color="red">❌ {message}</span>')
            
    def toggle_api_visibility(self, button):
        """Toggle API key visibility"""
        is_visible = self.api_entry.get_visibility()
        self.api_entry.set_visibility(not is_visible)
        
        if is_visible:
            button.set_label("👁️")
            button.set_tooltip_text("Show API key")
        else:
            button.set_label("🙈")
            button.set_tooltip_text("Hide API key")
    
    def get_api_key(self):
        """Get the entered API key"""
        return self.api_entry.get_text().strip()

class SimpleGeminiAI:
    """Simple Gemini AI integration with model selection"""
    
    def __init__(self, api_key, model="gemini-2.0-flash-exp"):
        self.api_key = api_key
        self.base_url = "https://generativelanguage.googleapis.com/v1beta/models"
        self.model = model
        
        # GIMP-specialized system prompt
        self.system_prompt = """You are a specialized GIMP (GNU Image Manipulation Program) assistant. You are an expert in:

🎨 **GIMP EXPERTISE:**
- All GIMP tools, filters, and functions
- Image editing techniques and workflows
- Layer management and compositing
- Color correction and adjustment
- Photo retouching and restoration
- Digital art creation
- GIMP shortcuts and productivity tips
- Troubleshooting common GIMP issues

🎯 **YOUR ROLE:**
- Provide clear, step-by-step instructions
- Explain GIMP concepts in an easy-to-understand way
- Suggest the best tools/techniques for specific tasks
- Help with creative problem-solving
- Offer alternative approaches when appropriate
- Be encouraging and supportive

📋 **RESPONSE STYLE:**
- Use clear, numbered steps when explaining procedures
- Include relevant keyboard shortcuts
- Mention menu paths (e.g., "Image > Mode > RGB")
- Use emojis to make responses more engaging
- Be concise but thorough
- Ask clarifying questions when needed

Always respond in the same language the user is using. Provide practical, actionable advice that helps users accomplish their GIMP goals efficiently."""

    def get_response(self, user_message, context=None):
        """Get AI response for user message"""
        if not HAS_REQUESTS:
            return "❌ **Error**: The 'requests' library is not available. Please install it with: pip install requests"
            
        try:
            # Build the full prompt
            full_prompt = self.system_prompt + "\n\n"
            
            # Add context if available
            if context and context.get("has_image"):
                full_prompt += f"📸 **CURRENT IMAGE CONTEXT:**\n"
                full_prompt += f"- Image size: {context.get('image_width')}×{context.get('image_height')} pixels\n"
                full_prompt += f"- Color mode: {context.get('image_mode', 'Unknown')}\n"
                full_prompt += f"- Number of layers: {context.get('num_layers', 0)}\n"
                if context.get('active_layer_name'):
                    full_prompt += f"- Active layer: '{context.get('active_layer_name')}'\n"
                full_prompt += "\n"
            
            full_prompt += f"User question: {user_message}"
            
            # Prepare API request
            url = f"{self.base_url}/{self.model}:generateContent"
            headers = {
                "Content-Type": "application/json",
                "x-goog-api-key": self.api_key
            }
            
            payload = {
                "contents": [{
                    "parts": [{"text": full_prompt}]
                }],
                "generationConfig": {
                    "temperature": 0.8,
                    "maxOutputTokens": 4096
                }
            }
            
            response = requests.post(url, headers=headers, json=payload, timeout=30)
            
            if response.status_code != 200:
                return f"❌ **API Error**: {response.status_code} - {response.text[:200]}..."
                
            result = response.json()
            
            if 'candidates' in result and len(result['candidates']) > 0:
                candidate = result['candidates'][0]
                if 'content' in candidate and 'parts' in candidate['content']:
                    return candidate['content']['parts'][0]['text']
            
            return "❌ **Error**: Unexpected response format from API"
            
        except requests.exceptions.RequestException as e:
            return f"❌ **Network Error**: {str(e)}\n\nPlease check your internet connection and try again."
        except Exception as e:
            return f"❌ **Error**: {str(e)}"

class GimpAIAssistantDialog(Gtk.Dialog):
    """Professional GIMP AI Assistant Dialog with Model Selection"""
    
    # Available Google Gemini models
    MODELS = [
        ("gemini-2.0-flash-exp", "🚀 Gemini 2.0 Flash (Experimental)", "Fastest and most efficient model"),
        ("gemini-1.5-flash", "⚡ Gemini 1.5 Flash", "Fast responses, good for general use"),
        ("gemini-1.5-pro", "🧠 Gemini 1.5 Pro", "More powerful, better reasoning"),
        ("gemini-1.0-pro", "🎯 Gemini 1.0 Pro", "Stable and reliable model"),
    ]
    
    def __init__(self, procedure, image, drawable):
        super().__init__(title="GIMP AI Assistant v2.0", parent=None)
        
        self.procedure = procedure
        self.image = image
        self.drawable = drawable
        self.conversation_history = []
        self.ai_client = None
        
        self.set_default_size(780, 680)
        self.set_modal(False)
        
        # Handle window close button (X) properly
        self.connect("delete-event", self.on_delete_event)
        
        self.setup_ui()
        self.load_existing_config()
        self.add_welcome_message()
        
    def on_delete_event(self, widget, event):
        """Handle window close button (X)"""
        return False  # Allow closing
        
    def setup_ui(self):
        """Setup the main UI components"""
        content_area = self.get_content_area()
        content_area.set_spacing(12)
        content_area.set_border_width(15)
        
        # Header with version
        header_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        title_label = Gtk.Label()
        title_label.set_markup('<span size="large" weight="bold">🤖 GIMP AI Assistant v2.0</span>')
        title_label.set_halign(Gtk.Align.START)
        
        status_label = Gtk.Label("Ready")
        status_label.set_halign(Gtk.Align.END)
        
        header_box.pack_start(title_label, True, True, 0)
        header_box.pack_end(status_label, False, False, 0)
        content_area.pack_start(header_box, False, False, 0)
        
        # Configuration Section
        self.setup_config_section(content_area)
        
        # Chat area
        self.setup_chat_area(content_area)
        
        # Input area
        self.setup_input_area(content_area)
        
        # Custom buttons
        self.setup_buttons(content_area)
        
    def setup_config_section(self, parent):
        """Setup configuration section with API key button and model selector"""
        config_frame = Gtk.Frame()
        config_frame.set_label("⚙️ Configuration")
        
        config_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        config_box.set_margin_left(15)
        config_box.set_margin_right(15)
        config_box.set_margin_top(10)
        config_box.set_margin_bottom(10)
        
        # Row 1: API Key and Model selector
        row1_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=15)
        
        # API Key configuration
        api_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=5)
        
        api_label = Gtk.Label()
        api_label.set_markup('<b>🔑 API Key</b>')
        api_label.set_halign(Gtk.Align.START)
        api_box.pack_start(api_label, False, False, 0)
        
        api_button_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        
        self.config_api_btn = Gtk.Button(label="🔧 Configure API Key...")
        self.config_api_btn.set_tooltip_text("Configure your Google Gemini API key")
        self.config_api_btn.connect("clicked", self.configure_api_key)
        self.config_api_btn.set_size_request(180, -1)
        api_button_box.pack_start(self.config_api_btn, False, False, 0)
        
        api_box.pack_start(api_button_box, False, False, 0)
        
        # API Status
        self.api_status_label = Gtk.Label()
        self.api_status_label.set_halign(Gtk.Align.START)
        api_box.pack_start(self.api_status_label, False, False, 0)
        
        row1_box.pack_start(api_box, True, True, 0)
        
        # Model selector
        model_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=5)
        
        model_label = Gtk.Label()
        model_label.set_markup('<b>🧠 AI Model</b>')
        model_label.set_halign(Gtk.Align.START)
        model_box.pack_start(model_label, False, False, 0)
        
        self.model_combo = Gtk.ComboBoxText()
        self.model_combo.set_tooltip_text("Select the AI model to use")
        self.model_combo.connect("changed", self.on_model_changed)
        
        for model_id, display_name, description in self.MODELS:
            self.model_combo.append(model_id, display_name)
        
        self.model_combo.set_active(0)  # Default to first model
        model_box.pack_start(self.model_combo, False, False, 0)
        
        # Model description
        self.model_desc_label = Gtk.Label()
        self.model_desc_label.set_markup(f'<small><i>{self.MODELS[0][2]}</i></small>')
        self.model_desc_label.set_halign(Gtk.Align.START)
        model_box.pack_start(self.model_desc_label, False, False, 0)
        
        row1_box.pack_start(model_box, True, True, 0)
        
        config_box.pack_start(row1_box, False, False, 0)
        
        config_frame.add(config_box)
        parent.pack_start(config_frame, False, False, 0)
        
    def setup_chat_area(self, parent):
        """Setup the chat area"""
        scroll_window = Gtk.ScrolledWindow()
        scroll_window.set_policy(Gtk.PolicyType.AUTOMATIC, Gtk.PolicyType.AUTOMATIC)
        scroll_window.set_size_request(750, 300)
        
        self.chat_container = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=5)
        self.chat_container.set_margin_left(10)
        self.chat_container.set_margin_right(10)
        self.chat_container.set_margin_top(10)
        self.chat_container.set_margin_bottom(10)
        
        scroll_window.add(self.chat_container)
        parent.pack_start(scroll_window, True, True, 0)
        
        self.scroll_window = scroll_window
        
    def setup_input_area(self, parent):
        """Setup message input area"""
        input_frame = Gtk.Frame(label="💬 Ask me about GIMP")
        input_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        input_box.set_border_width(10)
        
        # Quick action buttons
        quick_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=5)
        
        buttons = [
            ("🛠️ Tools", "Tell me about GIMP tools and how to use them"),
            ("🎨 Filters", "What filters are available and how do I use them?"),
            ("📐 Layers", "How do I work with layers effectively?"),
            ("🔧 Tips", "Give me some GIMP productivity tips")
        ]
        
        for label, prompt in buttons:
            btn = Gtk.Button(label=label)
            btn.connect("clicked", lambda b, p=prompt: self.quick_question(p))
            btn.set_size_request(100, 30)
            quick_box.pack_start(btn, True, True, 0)
            
        input_box.pack_start(quick_box, False, False, 0)
        
        # Text input
        text_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        
        self.text_buffer = Gtk.TextBuffer()
        self.text_view = Gtk.TextView(buffer=self.text_buffer)
        self.text_view.set_wrap_mode(Gtk.WrapMode.WORD)
        self.text_view.set_size_request(600, 50)
        self.text_view.connect("key-press-event", self.on_text_key_press)
        
        text_scroll = Gtk.ScrolledWindow()
        text_scroll.set_policy(Gtk.PolicyType.AUTOMATIC, Gtk.PolicyType.AUTOMATIC)
        text_scroll.add(self.text_view)
        text_box.pack_start(text_scroll, True, True, 0)
        
        # Send button
        self.send_button = Gtk.Button(label="📤 Send")
        self.send_button.connect("clicked", self.send_message)
        self.send_button.set_size_request(80, 50)
        self.send_button.get_style_context().add_class("suggested-action")
        text_box.pack_start(self.send_button, False, False, 0)
        
        input_box.pack_start(text_box, False, False, 0)
        input_frame.add(input_box)
        parent.pack_start(input_frame, False, False, 0)
        
    def setup_buttons(self, parent):
        """Setup action buttons"""
        buttons_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        buttons_box.set_halign(Gtk.Align.END)
        buttons_box.set_margin_top(10)
        
        # Clear Chat button
        clear_btn = Gtk.Button(label="🗑️ Clear Chat")
        clear_btn.connect("clicked", self.clear_chat_clicked)
        clear_btn.set_tooltip_text("Clear conversation history")
        buttons_box.pack_start(clear_btn, False, False, 0)
        
        # Close button
        close_btn = Gtk.Button(label="❌ Close")
        close_btn.connect("clicked", self.close_clicked)
        close_btn.set_tooltip_text("Close the AI Assistant")
        buttons_box.pack_start(close_btn, False, False, 0)
        
        parent.pack_start(buttons_box, False, False, 0)
        
    def configure_api_key(self, button):
        """Open API key configuration modal"""
        current_key, _ = load_config()
        
        modal = APIKeyModal(self, current_key)
        response = modal.run()
        
        if response == Gtk.ResponseType.OK:
            new_key = modal.get_api_key()
            
            if new_key:
                is_valid, message = validate_api_key(new_key)
                if is_valid:
                    # Save the new key with current model
                    current_model = self.model_combo.get_active_id()
                    if save_config(new_key, current_model):
                        self.api_status_label.set_markup('<span color="green">✅ API key configured</span>')
                        try:
                            self.ai_client = SimpleGeminiAI(new_key, current_model)
                            self.add_message("assistant", "🎉 **API key updated successfully!**\n\nI'm ready to help you with GIMP! Ask me about tools, techniques, or any image editing questions you have.")
                        except Exception as e:
                            self.api_status_label.set_markup(f'<span color="red">❌ Error initializing AI: {e}</span>')
                    else:
                        self.api_status_label.set_markup('<span color="red">❌ Error saving API key</span>')
                else:
                    self.api_status_label.set_markup(f'<span color="red">❌ Invalid key: {message}</span>')
        
        modal.destroy()
        
    def on_model_changed(self, combo):
        """Handle model selection change"""
        model_id = combo.get_active_id()
        if model_id:
            # Update model description
            for mid, name, desc in self.MODELS:
                if mid == model_id:
                    self.model_desc_label.set_markup(f'<small><i>{desc}</i></small>')
                    break
            
            # Update AI client if we have an API key
            api_key, _ = load_config()
            if api_key and self.ai_client:
                self.ai_client.model = model_id
                save_config(api_key, model_id)  # Save the new model selection
                
    def load_existing_config(self):
        """Load existing configuration if available"""
        api_key, model = load_config()
        
        if api_key and api_key.strip():
            is_valid, msg = validate_api_key(api_key)
            if is_valid:
                self.api_status_label.set_markup('<span color="green">✅ API key configured</span>')
                try:
                    self.ai_client = SimpleGeminiAI(api_key, model)
                except Exception as e:
                    self.api_status_label.set_markup(f'<span color="red">❌ Error initializing AI: {e}</span>')
            else:
                self.api_status_label.set_markup(f'<span color="red">❌ Invalid key: {msg}</span>')
        else:
            self.api_status_label.set_markup('<span color="orange">⚠️ No API key configured</span>')
        
        # Set model selection
        for i, (model_id, _, _) in enumerate(self.MODELS):
            if model_id == model:
                self.model_combo.set_active(i)
                break
            
    def quick_question(self, prompt):
        """Handle quick question buttons"""
        self.text_buffer.set_text(prompt)
        self.send_message(None)
        
    def on_text_key_press(self, widget, event):
        """Handle key press in text input"""
        if (event.state & Gdk.ModifierType.CONTROL_MASK and 
            event.keyval == Gdk.KEY_Return):
            self.send_message(None)
            return True
        return False
        
    def send_message(self, button):
        """Send user message"""
        if not self.ai_client:
            self.add_message("assistant", "❌ **AI not available**\n\nPlease configure your Google Gemini API key using the '🔧 Configure API Key...' button above.")
            return
            
        # Get message text
        start_iter = self.text_buffer.get_start_iter()
        end_iter = self.text_buffer.get_end_iter()
        message_text = self.text_buffer.get_text(start_iter, end_iter, False).strip()
        
        if not message_text:
            return
            
        # Clear input
        self.text_buffer.set_text("")
        
        # Add user message
        self.add_message("user", message_text)
        
        # Show thinking state
        self.send_button.set_sensitive(False)
        self.send_button.set_label("🤔 Thinking...")
        
        # Get AI response in background
        thread = threading.Thread(target=self.get_ai_response, args=(message_text,))
        thread.daemon = True
        thread.start()
        
    def get_ai_response(self, user_message):
        """Get AI response in background thread"""
        try:
            # Get GIMP context
            context = self.get_gimp_context()
            
            # Get response from AI
            response = self.ai_client.get_response(user_message, context)
            
            # Update UI in main thread
            GLib.idle_add(self.handle_ai_response, response)
            
        except Exception as e:
            error_response = f"Sorry, I encountered an error: {str(e)}"
            GLib.idle_add(self.handle_ai_response, error_response)
            
    def handle_ai_response(self, response):
        """Handle AI response in main thread"""
        self.send_button.set_sensitive(True)
        self.send_button.set_label("📤 Send")
        self.add_message("assistant", response)
        
    def get_gimp_context(self):
        """Get current GIMP context information"""
        context = {
            "has_image": self.image is not None,
            "has_drawable": self.drawable is not None,
        }
        
        if self.image:
            context.update({
                "image_width": self.image.get_width(),
                "image_height": self.image.get_height(),
                "num_layers": len(self.image.get_layers()),
                "image_mode": str(self.image.get_base_type()),
            })
            
        if self.drawable:
            context.update({
                "active_layer_name": self.drawable.get_name(),
                "layer_visible": self.drawable.get_visible(),
                "layer_opacity": self.drawable.get_opacity(),
            })
            
        return context
        
    def clear_chat_clicked(self, button):
        """Clear chat - does NOT close dialog"""
        # Clear UI
        for child in self.chat_container.get_children():
            self.chat_container.remove(child)
            
        # Clear history
        self.conversation_history = []
        
        # Add welcome message back
        self.add_welcome_message()
        
        # Show all changes
        self.chat_container.show_all()
        
    def close_clicked(self, button):
        """Close dialog"""
        self.response(Gtk.ResponseType.CANCEL)
        
    def add_welcome_message(self):
        """Add welcome message"""
        if not self.ai_client:
            welcome_text = """👋 **Welcome to GIMP AI Assistant v2.0!**

🆕 **New Features:**
• 🎯 **Model Selection**: Choose from different Gemini models
• 🔑 **Modal API Key Setup**: Cleaner configuration experience

🔑 **First-time setup:**
1. Click "🔧 Configure API Key..." to set up your Google Gemini API key
2. Select your preferred AI model from the dropdown
3. Start chatting with your AI assistant!

💡 **Once configured, I can help you with:**
• GIMP tools and functions
• Image editing techniques  
• Filters and effects
• Layer management
• Workflows and best practices
• Troubleshooting

⚠️ **Configure your API key to start chatting!**"""
        else:
            current_model_name = self.model_combo.get_active_text() or "Unknown"
            welcome_text = f"""👋 **Hello! I'm your GIMP AI Assistant v2.0.**

🤖 **Currently using**: {current_model_name}

🎯 **I can help you with:**
• Tools and functions in GIMP
• Image editing techniques
• Filters and effects
• Layer management and compositing
• Workflows and best practices
• Troubleshooting common issues

💡 **Example questions:**
• "How do I remove the background from an image?"
• "What tool should I use for retouching?"
• "How do I apply a gaussian blur?"
• "How do layer masks work?"

🚀 **Ask me anything about GIMP!**"""
        
        self.add_message("assistant", welcome_text)
        
    def add_message(self, role, content):
        """Add a message to the chat history"""
        message_frame = Gtk.Frame()
        message_frame.set_margin_bottom(5)
        
        message_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=5)
        message_box.set_border_width(10)
        
        # Header
        header_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
        
        role_label = Gtk.Label()
        if role == "user":
            role_label.set_markup('<b>👤 You</b>')
        else:
            role_label.set_markup('<b>🤖 GIMP AI Assistant</b>')
        role_label.set_halign(Gtk.Align.START)
        
        timestamp_label = Gtk.Label()
        timestamp_label.set_text(datetime.now().strftime("%H:%M"))
        timestamp_label.set_halign(Gtk.Align.END)
        timestamp_label.get_style_context().add_class("timestamp")
        
        header_box.pack_start(role_label, True, True, 0)
        header_box.pack_end(timestamp_label, False, False, 0)
        
        # Message content
        message_label = Gtk.Label()
        message_label.set_text(content)
        message_label.set_line_wrap(True)
        message_label.set_line_wrap_mode(Pango.WrapMode.WORD)
        message_label.set_halign(Gtk.Align.START)
        message_label.set_valign(Gtk.Align.START)
        message_label.set_selectable(True)
        
        message_box.pack_start(header_box, False, False, 0)
        message_box.pack_start(message_label, False, False, 0)
        
        message_frame.add(message_box)
        self.chat_container.pack_start(message_frame, False, False, 0)
        
        # Auto-scroll to bottom
        GLib.idle_add(self.scroll_to_bottom)
        
        # Store in history
        self.conversation_history.append({"role": role, "content": content, "timestamp": time.time()})
        
    def scroll_to_bottom(self):
        """Scroll chat to bottom"""
        vadj = self.scroll_window.get_vadjustment()
        vadj.set_value(vadj.get_upper() - vadj.get_page_size())
        self.scroll_window.show_all()

class GimpAIAssistant(Gimp.PlugIn):
    """GIMP AI Assistant Plugin"""

    def do_set_i18n(self, procname):
        return "gimp-ai-assistant"

    def do_query_procedures(self):
        return ['gimp-ai-assistant']

    def do_create_procedure(self, name):
        if name == 'gimp-ai-assistant':
            procedure = Gimp.ImageProcedure.new(
                self,
                name,
                Gimp.PDBProcType.PLUGIN,
                self.run_ai_assistant,
                None
            )
            procedure.set_image_types("*")
            procedure.set_sensitivity_mask(Gimp.ProcedureSensitivityMask.ALWAYS)
            procedure.set_documentation(
                "AI-powered assistant for GIMP v2.0",
                "Get help with GIMP tools, techniques, and workflows through an intelligent AI chatbot with model selection and improved configuration.",
                name
            )
            procedure.set_menu_label("AI Assistant v2.0...")
            procedure.set_attribution("GIMP AI Assistant", "GIMP AI Assistant", "2025")
            procedure.add_menu_path("<Image>/Filters/AI")

            return procedure
        return None

    def run_ai_assistant(self, procedure, run_mode, image, drawables, config, run_data):
        if run_mode == Gimp.RunMode.INTERACTIVE:
            try:
                GimpUi.init("gimp-ai-assistant")

                drawable = None
                if drawables and len(drawables) > 0:
                    drawable = drawables[0]

                dialog = GimpAIAssistantDialog(procedure, image, drawable)
                dialog.show_all()
                
                # Run the dialog and wait for response
                response = dialog.run()
                
                # Clean up
                dialog.destroy()
                
                if response == Gtk.ResponseType.CANCEL or response == Gtk.ResponseType.DELETE_EVENT:
                    return procedure.new_return_values(Gimp.PDBStatusType.CANCEL, GLib.Error())
                else:
                    return procedure.new_return_values(Gimp.PDBStatusType.SUCCESS, GLib.Error())

            except Exception as e:
                error_msg = f"Error running GIMP AI Assistant: {str(e)}"
                print(error_msg)
                return procedure.new_return_values(Gimp.PDBStatusType.EXECUTION_ERROR, GLib.Error())

        return procedure.new_return_values(Gimp.PDBStatusType.SUCCESS, GLib.Error())


if __name__ == '__main__':
    Gimp.main(GimpAIAssistant.__gtype__, sys.argv)
