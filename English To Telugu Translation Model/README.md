# 🌐 English ➜ Telugu Translator using NLLB-200

This project demonstrates how to fine-tune [Facebook's NLLB-200 distilled model](https://huggingface.co/facebook/nllb-200-distilled-600M) for translating English to Telugu using Hugging Face Transformers.

---

## 🚀 Features

- 🔤 Converts tab-separated bilingual data into JSONL
- 🧠 Fine-tunes `nllb-200-distilled-600M` on your custom English–Telugu dataset
- 🗣️ Translates English sentences into grammatically correct Telugu
- 💾 Saves and reloads the trained model for inference

---

## 🛠️ Setup

### 1. Clone the repository
```bash
git clone https://github.com/your-username/translator.git
cd translator
```

### 2. Install dependencies

Make sure you're using Python 3.10 or 3.11.
```bash
pip install torch transformers datasets
```

---

## 🧩 Step-by-Step Usage

### 1. ✅ Data Preparation

Format your bilingual dataset like:
```txt
Hello, how are you?	హలో, మీరు ఎలా ఉన్నారు?
I am going to school.	నేను పాఠశాలకు వెళ్తున్నాను.
```

Then run the conversion script:
# Converts to JSONL format
en_te_data.txt → en_te_translation.jsonl

### 2. 🎯 Fine-tuning the Model

Run all cells in translator.ipynb to:

Load and preprocess the data

Fine-tune the facebook/nllb-200-distilled-600M model

Save the model to ./nllb_en_te_finetuned/

### 3. 🔍 Inference Example

Once fine-tuned, test it like this:
```python
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

model_path = "./nllb_en_te_finetuned"
tokenizer = AutoTokenizer.from_pretrained(model_path)
model = AutoModelForSeq2SeqLM.from_pretrained(model_path)

SRC_LANG = "eng_Latn"
TGT_LANG = "tel_Telu"

def translate_en_to_te(sentence):
    input_text = f"{SRC_LANG}: {sentence.strip()}"
    inputs = tokenizer(input_text, return_tensors="pt")
    tgt_id = tokenizer.convert_tokens_to_ids(TGT_LANG)
    outputs = model.generate(
        **inputs,
        forced_bos_token_id=tgt_id,
        max_new_tokens=200,
        num_beams=4
    )
    return tokenizer.decode(outputs[0], skip_special_tokens=True)

print(translate_en_to_te("I am learning Telugu."))
```

---

## 🧠 Model Used

- Base: facebook/nllb-200-distilled-600M

- Language Pair: eng_Latn ➜ tel_Telu

- Tokenizer: AutoTokenizer with language code prefix

---

## 📦 Output

- Translated sentences from English to Telugu

- Fine-tuned model in nllb_en_te_finetuned/ folder
