# UI Wireframes (Text-Based Descriptions)

## Main Chat Screen
```
+-----------------------------+
| [Model: LLaMA-3 Mini] [⚙️] |
+-----------------------------+
|                             |
| User: Hello, how are you?   |
|                             |
| Assistant: I'm doing well,  |
| thank you! How can I help?  |
| [Regenerate] [Copy]         |
|                             |
| [Streaming dots...]         |
|                             |
+-----------------------------+
| [Input Field] [Send]        |
+-----------------------------+
```

### Features
- **Top Bar**: Current model indicator, settings access
- **Chat Bubble**: Markdown rendering, code syntax highlighting
- **Streaming Animation**: Dots or typing indicator during generation
- **Action Buttons**: Regenerate response, copy to clipboard
- **Input Bar**: Text field with send button, supports multi-line

## Settings Screen
```
+-----------------------------+
| Settings                    |
+-----------------------------+
| Model Selection             |
| - LLaMA-3 Mini (Default)    |
| - Phi-3 Mini                |
| - Mistral-7B                |
| - TinyLlama (Low RAM)       |
|                             |
| Performance                 |
| - Token Speed: 25 t/s       |
| - Memory Usage: 1.2 GB      |
| - Battery Mode: On          |
|                             |
| Privacy                     |
| - Local Only: Enabled       |
| - Encryption: Secure Enclave|
|                             |
| Debug                       |
| - Inference Logs            |
| - Memory Graph              |
+-----------------------------+
```

### Features
- **Model Swapper**: Dropdown for local model selection
- **Metrics Dashboard**: Real-time performance stats
- **Privacy Controls**: Toggle encryption, confirm local-only
- **Debug Tools**: For developers (optional in release)

## Conversation History
```
+-----------------------------+
| Conversations               |
+-----------------------------+
| [New Chat]                  |
|                             |
| Chat 1: AI Ethics Discussion|
| [Delete]                    |
|                             |
| Chat 2: Code Review         |
| [Delete]                    |
|                             |
| Chat 3: Travel Planning     |
| [Delete]                    |
+-----------------------------+
```

### Features
- **List View**: Encrypted conversation titles
- **Actions**: New chat, delete conversation
- **Persistence**: Local encrypted storage only

## Wireframe Notes
- **Dark Mode Default**: High contrast for battery saving
- **Responsive**: Adapts to iPhone/iPad screen sizes
- **Accessibility**: VoiceOver support, dynamic text sizing
- **Animations**: Smooth transitions, subtle streaming effects
