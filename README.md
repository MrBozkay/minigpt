# 🤖 MiniGPT

**MiniGPT** is a clean, educational, and modular implementation of a GPT-style Large Language Model (LLM) built from scratch using PyTorch. It is designed to help you understand the inner workings of modern LLMs, from tokenization to the Transformer architecture.

![MiniGPT Architecture](https://raw.githubusercontent.com/mustafa/minigpt/main/assets/architecture.png)
*(Note: Placeholder for architecture diagram)*

## 🚀 Features

- **Modular Design**: Cleanly separated components (Attention, Decoder, Embeddings) in `src/minigpt/layers`.
- **Educational Code**: Heavily commented code to explain the "why" and "how".
- **Custom Tokenizer**: BPE tokenizer implementation included.
- **PyTorch Native**: Built with pure PyTorch for maximum transparency.

## 📦 Installation

Clone the repository and install the package:

```bash
git clone https://github.com/mustafa/minigpt.git
cd minigpt
pip install -e .
```

## 💻 Usage

Here's a quick example of how to use MiniGPT:

```python
import torch
from minigpt import MiniGPT, Tokenizer

# 1. Initialize Tokenizer
tokenizer = Tokenizer("assets/hf_tokenizer.json")

# 2. Initialize Model
model = MiniGPT(
    vocab_size=len(tokenizer.vocab),
    embedding_dim=256,
    num_heads=4,
    context_length=128,
    num_layers=4
)

# 3. Generate Text
input_text = "Once upon a time"
input_ids = tokenizer.encode(input_text).unsqueeze(0)
output_ids = model.generate(input_ids, max_new_tokens=20)
output_text = tokenizer.decode(output_ids)

print(output_text)
```

## 🗺️ Roadmap

Check out our [ROADMAP.md](ROADMAP.md) to see what's coming next! We plan to add KV Cache, Flash Attention, and more.

## 📂 Project Structure

```
minigpt/
├── src/
│   └── minigpt/
│       ├── layers/       # Transformer components (Attention, MLP, etc.)
│       ├── model.py      # Main MiniGPT model class
│       ├── tokenizer.py  # BPE Tokenizer
│       └── dataset.py    # Data loading utilities
├── notebooks/            # Educational notebooks and tutorials
├── assets/               # Vocab files and images
├── tests/                # Unit tests
├── pyproject.toml        # Project configuration
└── ROADMAP.md            # Future plans
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License.
