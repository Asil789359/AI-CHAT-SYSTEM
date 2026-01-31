# Core ML Model Conversion Pipeline

## Overview
This pipeline converts pre-trained LLMs (LLaMA-2/3, Phi-3, Mistral-7B) into optimized Core ML .mlpackage format for on-device inference.

## Supported Models
- LLaMA-2 / LLaMA-3 (distilled variants)
- Phi-3 Mini
- Mistral-7B
- TinyLlama (fallback)

## Conversion Steps

### 1. Model Preparation
- Download pre-trained weights (Hugging Face / local)
- Apply quantization: INT8 primary, INT4 experimental
- Optimize for ≤7B parameters

### 2. Core ML Conversion
```bash
# Using coremltools
import coremltools as ct

# Load quantized model
model = ct.convert(
    torch_model,
    inputs=[ct.TensorType(shape=(1, 512), dtype=np.int32)],  # seq_len adjustable
    outputs=[ct.TensorType(dtype=np.float32)],
    compute_units=ct.ComputeUnits.CPU_AND_NEURAL_ENGINE
)

# Save as .mlpackage
model.save("model.mlpackage")
```

### 3. Optimization Passes
- **Weight Quantization**: INT8/INT4 using affine quantization
- **Pruning**: Remove redundant weights
- **Layer Fusion**: Combine compatible ops
- **ANE Optimization**: Target Apple Neural Engine

### 4. Validation
- Test inference accuracy vs. original
- Benchmark latency on target devices
- Verify memory usage <1.5GB

## Pipeline Automation
- **Tools**: Python scripts with coremltools, transformers
- **CI/CD**: GitHub Actions for automated conversion
- **Versioning**: Model versions tied to app releases

## Fallback Strategy
- If conversion fails, use pre-converted community models
- Auto-downgrade to smaller models on low-RAM devices
