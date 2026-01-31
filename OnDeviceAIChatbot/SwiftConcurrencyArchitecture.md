# Swift Concurrency Architecture

## Overview
The app leverages Swift Concurrency (async/await, Actors) to ensure thread-safe, efficient inference and UI updates. All heavy computations run off the main thread to maintain smooth UX.

## Key Components

### 1. ChatActor (Main Controller)
```swift
actor ChatActor {
    private var conversation: [Message] = []
    private let inferenceEngine: InferenceEngine
    
    func sendMessage(_ text: String) async throws -> AsyncThrowingStream<String, Error> {
        // Tokenize and start inference
        let tokens = await inferenceEngine.tokenize(text)
        return await inferenceEngine.generateStream(tokens: tokens)
    }
    
    func saveConversation() async {
        // Encrypt and save to disk
    }
}
```

### 2. InferenceEngine (Actor)
```swift
actor InferenceEngine {
    private var model: MLModel?
    private var kvCache: KVCache?
    
    func loadModel(_ modelName: String) async throws {
        // Memory-mapped loading
        model = try await MLModel.loadModel(modelName)
        kvCache = KVCache()
    }
    
    func generateStream(tokens: [Int]) -> AsyncThrowingStream<String, Error> {
        AsyncThrowingStream { continuation in
            Task {
                do {
                    var currentTokens = tokens
                    while true {
                        let nextToken = try await self.predictNext(currentTokens)
                        let text = self.decodeToken(nextToken)
                        continuation.yield(text)
                        currentTokens.append(nextToken)
                        
                        // Check for end token or user cancellation
                        if nextToken == endToken { break }
                    }
                    continuation.finish()
                } catch {
                    continuation.finish(throwing: error)
                }
            }
        }
    }
}
```

### 3. MemoryManager (Actor)
```swift
actor MemoryManager {
    private var activeTasks: [Task<Void, Never>] = []
    
    func monitorRAMPressure() async {
        // Observe UIApplication.didReceiveMemoryWarningNotification
        // Trigger cleanup if pressure high
    }
    
    func cleanupOnBackground() async {
        // Cancel active inference, free KV-cache
    }
}
```

## Concurrency Patterns
- **Async/Await**: For sequential operations (tokenization, inference)
- **AsyncThrowingStream**: For streaming token generation to UI
- **Task Groups**: For parallel model loading (if multi-model)
- **Actors**: Isolate mutable state (conversation, KV-cache)
- **MainActor**: UI updates only on main thread

## Error Handling
- **Cancellation**: User can cancel generation mid-stream
- **Recovery**: Resume partial generations on crash
- **Fallbacks**: Switch to CPU if ANE fails

## Performance
- **Off-Main Thread**: All inference runs in background
- **Priority**: .userInitiated for chat, .background for cleanup
- **Cooperative Cancellation**: Respect thermal/battery limits
