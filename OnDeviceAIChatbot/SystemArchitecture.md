# System Architecture Diagram

## High-Level Overview
```
[User Interface Layer]
    ↓ (SwiftUI)
[Chat Controller] (Swift Concurrency Actor)
    ↓ (Async Inference)
[Inference Engine] (Core ML + Metal)
    ↓ (Model Loading)
[Model Storage] (Memory-Mapped .mlpackage)
    ↓ (KV-Cache)
[Persistent Storage] (Encrypted SQLite)
```

## Components

### 1. User Interface Layer
- **Framework**: SwiftUI
- **Features**:
  - ChatGPT-style chat interface
  - Streaming token animation
  - Markdown rendering with syntax highlighting
  - Dark mode default
  - Conversation persistence UI

### 2. Chat Controller
- **Pattern**: Actor (Swift Concurrency)
- **Responsibilities**:
  - Manage conversation state
  - Handle user input/output
  - Coordinate inference requests
  - Memory pressure monitoring
  - Background task management

### 3. Inference Engine
- **Core ML**: Primary inference backend
- **Metal**: GPU acceleration fallback
- **Features**:
  - Quantized model loading (INT8/INT4)
  - Token streaming
  - KV-cache reuse
  - Speculative decoding (optional)
  - Thermal state monitoring

### 4. Model Storage
- **Format**: Core ML .mlpackage
- **Optimization**:
  - Memory-mapped loading
  - Lazy layer activation
  - Weight sharing
  - On-demand model swapping

### 5. Persistent Storage
- **Encryption**: Secure Enclave keys
- **Data**: Conversations, model metadata
- **Framework**: Core Data / SQLite

## Data Flow
1. User inputs message → Chat Controller
2. Controller tokenizes prompt → Inference Engine
3. Engine performs batched generation → Streams tokens back
4. Controller updates UI with streaming response
5. Conversation saved to encrypted storage

## Performance Optimizations
- **Memory**: RAM pressure handling, auto cleanup
- **Battery**: Dynamic throttling, thermal detection
- **Latency**: First token <1.5s, subsequent <40ms
