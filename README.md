# 🤖 MiniGPT

![MiniGPT Cover](assets/minigpt_cover.png)

**MiniGPT** is a clean, educational, and modular implementation of a GPT-style Large Language Model (LLM) built from scratch using PyTorch. It is designed to demystify the inner workings of modern LLMs, taking you on a journey from raw text to a functioning generative model.

## 🌟 Why MiniGPT?

Understanding LLMs can be daunting. Frameworks like Hugging Face Transformers are powerful but abstract away the magic. **MiniGPT** peels back the layers:

*   **Educational First**: Every line of code is written to be read and understood.
*   **Modular Architecture**: Components like Multi-Head Attention, Feed Forward Networks, and Embeddings are isolated in `src/minigpt/layers`.
*   **From Scratch**: We build the Tokenizer, Dataset, and Model without relying on black-box libraries.

## 🏗️ Architecture

MiniGPT follows the standard GPT (Decoder-only Transformer) architecture.

```mermaid
graph TD
    Input[Input Text] --> Tokenizer[Tokenizer]
    Tokenizer --> Tokens[Token IDs]
    Tokens --> Embed[Embeddings + Positional Encoding]
    Embed --> Block1[Transformer Block 1]
    Block1 --> Block2[Transformer Block 2]
    Block2 --> BlockN[Transformer Block N]
    BlockN --> Norm[Layer Norm]
    Norm --> Head[Language Model Head]
    Head --> Logits[Logits]
    Logits --> Softmax[Softmax]
    Softmax --> Output[Next Token Probability]

    subgraph "Transformer Block"
    Block1
    end
```

## 🚀 Features

- **Modular Design**: Cleanly separated components in `src/minigpt/layers`.
- **Custom BPE Tokenizer**: Learn how text is turned into numbers.
- **PyTorch Native**: Built with pure PyTorch for maximum transparency.
- **Step-by-Step Notebooks**: A series of 11 notebooks guiding you through every step.

## 📦 Installation

Clone the repository and install the package in editable mode:

```bash
git clone https://github.com/mustafa/minigpt.git
cd minigpt
pip install -e .
```

## 💻 Usage

### Quick Start

Here's how to generate text with MiniGPT:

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
input_text = "The future of AI is"
input_ids = tokenizer.encode(input_text).unsqueeze(0)

# Generate 20 new tokens
output_ids = model.generate(input_ids, max_new_tokens=20)
output_text = tokenizer.decode(output_ids[0].tolist())

print(output_text)
```

## 📚 Course Structure

The `notebooks/` directory contains a structured course:

1.  **[00_introduction.ipynb](notebooks/00_introduction.ipynb)**: Setup and verification.
2.  **[01_tokenization.ipynb](notebooks/01_tokenization.ipynb)**: Building a BPE tokenizer.
3.  **[02_dataset.ipynb](notebooks/02_dataset.ipynb)**: Creating a PyTorch Dataset and DataLoader.
4.  **[03_embeddings.ipynb](notebooks/03_embeddings.ipynb)**: Understanding Embeddings and Positional Encoding.
5.  **[04_attention.ipynb](notebooks/04_attention.ipynb)**: The heart of the Transformer: Self-Attention.
6.  **[05_feed_forward.ipynb](notebooks/05_feed_forward.ipynb)**: Adding non-linearity with Feed Forward Networks.
7.  **[06_transformer_block.ipynb](notebooks/06_transformer_block.ipynb)**: Assembling the Transformer Block.
8.  **[07_model_architecture.ipynb](notebooks/07_model_architecture.ipynb)**: Putting it all together.
9.  **[08_inference.ipynb](notebooks/08_inference.ipynb)**: Generating text.
10. **[09_training_advanced.ipynb](notebooks/09_training_advanced.ipynb)**: Training the model.
11. **[10_pytorch_basics.ipynb](notebooks/10_pytorch_basics.ipynb)**: A primer on PyTorch (optional).

## 📂 Project Structure

```
minigpt/
├── src/
│   └── minigpt/
│       ├── layers/       # Transformer components (Attention, MLP, etc.)
│       ├── model.py      # Main MiniGPT model class
│       ├── tokenizer.py  # BPE Tokenizer
│       └── dataset.py    # Data loading utilities
├── notebooks/            # Educational notebooks
├── assets/               # Vocab files and images
├── tests/                # Unit tests
├── pyproject.toml        # Project configuration
└── README.md             # You are here
```

## 🤝 Contributing

Contributions are welcome! Whether it's fixing a typo, adding a new feature, or improving the documentation, please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License.
