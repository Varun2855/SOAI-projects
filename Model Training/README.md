# Leader Persona Chatbot - Model Training Project

## Project Overview

This project focuses on building a **Leader Persona Chatbot** that provides motivational, leadership-style responses in a conversational setting. The chatbot is trained on a custom dataset containing real-world styled dialogues between a "Leader" and a "User".  
The goal was to train a language model capable of generating contextually relevant, inspiring, and motivational responses that mimic the tone and style of the Leader persona.

---

## Dataset

- **Source:** Custom created dataset (`leader_chat_example.txt`)  
- **Format:** Conversational chat logs (similar to WhatsApp or SMS style)  
- **Size:** Small-scale dataset for educational purposes  

---

## 🛠️ Model Training Process

1. **Data Preprocessing:**
   - Cleaning raw chat data
   - Formatting into prompt-response pairs suitable for supervised learning

2. **Tokenization:**
   - Used a tokenizer compatible with the selected transformer architecture

3. **Model Architecture:**
   - Implemented a transformer-based language model architecture (e.g., GPT-like model)
   - Configured layers, embedding size, attention heads, etc.

4. **Training:**
   - Trained the model from scratch on our custom dataset
   - Used multiple epochs with batch-wise gradient updates
   - Loss function: Cross-Entropy Loss
   - Optimizer: AdamW

5. **Evaluation:**
   - Validated the model using held-out conversation samples
   - Manually checked model outputs for relevance and tone alignment

---

## Experimentation

Tests were run to:

- Fine-tune hyperparameters (learning rate, batch size, epochs)
- Test different data cleaning methods
- Observe overfitting behavior due to small dataset size

---

## Running the Notebook

We used two main notebooks for this project:

1. **leader_persona_train_separated.ipynb**  
   Focused on dataset preparation and splitting.

2. **train_leader_bot.ipynb**  
   Handled the model training loop, evaluation, and text generation.

## Tools and Environment
   Jupyter Notebook: For writing and executing Python code during the training process.

   Python 3.11

   PyTorch: Deep learning framework used for model building and training.

   Hugging Face Transformers: For model architecture and tokenizer support.

   Datasets library: For dataset loading and handling.

   Accelerate and PEFT: For optimizing and fine-tuning large language models.
   
   bitsandbytes: For memory-efficient training (quantization support).
