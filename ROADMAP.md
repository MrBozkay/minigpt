# 🗺️ MiniGPT Roadmap

This roadmap outlines the future development plans for MiniGPT. Our goal is to create a comprehensive, educational, yet powerful LLM implementation.

## Phase 1: Core Implementation (✅ Completed)
- [x] Basic Transformer Architecture (Decoder-only)
- [x] Multi-Head Self-Attention
- [x] Feed-Forward Networks (MLP)
- [x] Layer Normalization & Residual Connections
- [x] Tokenizer (BPE)
- [x] Data Loading Pipeline

## Phase 2: Optimization & Efficiency (🚧 In Progress)
- [ ] **KV Cache**: Implement Key-Value caching for faster inference.
- [ ] **Flash Attention**: Integrate Flash Attention for memory efficiency.
- [ ] **Mixed Precision Training**: Support fp16/bf16 training.
- [ ] **Gradient Checkpointing**: Reduce memory usage during training.

## Phase 3: Advanced Training Techniques
- [ ] **Distributed Training**: Support DDP (Distributed Data Parallel) and FSDP.
- [ ] **Instruction Tuning**: Implement SFT (Supervised Fine-Tuning) pipeline.
- [ ] **RLHF**: Reinforcement Learning from Human Feedback (PPO/DPO).

## Phase 4: Model Compression & Deployment
- [ ] **Quantization**: 4-bit and 8-bit quantization (GPTQ/AWQ).
- [ ] **LoRA/QLoRA**: Parameter-efficient fine-tuning.
- [ ] **ONNX Export**: Export model for deployment.
- [ ] **vLLM Integration**: Support high-throughput serving.

## Phase 5: Ecosystem & Tools
- [ ] **Hugging Face Integration**: Push to Hub, load from Hub.
- [ ] **Evaluation Harness**: Integrate with `lm-evaluation-harness`.
- [ ] **Web UI**: Simple Gradio/Streamlit interface for chatting.
