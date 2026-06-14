# 🖼️ Image Generation

**Image Generation** is a Python-based application that uses OpenAI's API to analyze user queries and determine whether an image should be generated or modified. Based on the analysis, it either triggers an image generation process or exits gracefully.

## 🚀 Features

- Detects if the user's prompt relates to image generation or editing
- Supports user-uploaded image context for generating new scenes
- Uses OpenAI's GPT model for query analysis
- Generates high-quality images from text and image prompts

## 📁 Project Structure
```
ImageGeneration/
│
├── .env # Environment variables (API keys, model name)
├── image_generator.py # ImageQueryProcessor class: handles prompt analysis and image generation
├── prompts.py # Prompt templates for query analysis
└── main.py # Entry point to run the image generation pipeline
```

## How to Install

1. **Clone the repository:**

```bash
git clone git@github.com:Jamshedfabtechsol/Image_Generation.git
cd ImageGeneration
```

2. Install the required dependencies:  

requirements.txt File:
```
openai
python-dotenv
```
```
pip install -r requirements.txt
```

3. Set up environment variables:
```
OPENAI_KEY=your_openai_api_key
GPT_MODEL=gpt-4.1
```

## How to Run
```
python main.py
```

