# 📸 Atulya World Quote Generator

<div align="center">

![Atulya World](https://via.placeholder.com/800x200/000000/FFFFFF?text=Atulya+World+Quote+Generator)

### _Transform profound words into stunning visual art_

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![PIL](https://img.shields.io/badge/PIL-Pillow-green?style=for-the-badge&logo=python&logoColor=white)](https://python-pillow.org)
[![Pixelfed](https://img.shields.io/badge/Pixelfed-API-orange?style=for-the-badge&logo=pixelfed&logoColor=white)](https://pixelfed.org)
[![License](https://img.shields.io/badge/License-MIT-red?style=for-the-badge)](LICENSE)

---

**✨ Where Wisdom Meets Visual Poetry ✨**

</div>

---

## 🌟 Overview

Atulya World Quote Generator is an elegant Python application that transforms profound quotes into beautifully crafted images, ready to be shared on social media. Each quote is rendered with **artistic precision** - words in pristine white, punctuation in passionate red - creating a visual rhythm that mirrors the depth of the text.

<div align="center">
  
### 🎨 *"Making words worth a thousand pictures"*

</div>

---

## ✨ Features That Inspire

| Feature                     | Description                                                                                    |
| --------------------------- | ---------------------------------------------------------------------------------------------- |
| 🖼️ **Perfect Centering**    | Every quote is automatically centered vertically, creating balanced, professional compositions |
| 🔴 **Red Punctuation**      | Punctuation marks glow in red, adding visual rhythm and emphasis                               |
| ⚪ **Crisp White Text**     | Words shine in pure white against your template background                                     |
| 📏 **Intelligent Wrapping** | Text automatically wraps to fit perfectly within the canvas                                    |
| 🚀 **Pixelfed Integration** | One-click posting to Pixelfed with proper formatting                                           |
| 🔐 **Environment Security** | API tokens stored safely in `.env` files                                                       |
| 🎯 **Batch Processing**     | Generate multiple quotes in a single run                                                       |

---

## 🏗️ Architecture

```
atulya_quote_generator/
├── 📁 templates/          # Background templates
│   └── template.png       # Your base image
├── 📁 quotes/
│   └── quotes.csv         # Your collection of quotes
├── 📁 fonts/
│   ├── CabinetGrotesk-Medium.ttf
│   └── CabinetGrotesk-Bold.ttf
├── 📁 output/             # Generated images appear here
├── 📄 main.py             # The magic happens here
├── 📄 .env                # Your secrets (create this)
└── 📄 requirements.txt    # Python dependencies
```

---

## 🚀 Quick Start

### Prerequisites

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/atulya-quote-generator.git
cd atulya-quote-generator

# 2. Install dependencies
pip install -r requirements.txt
```

### 📦 Dependencies

```txt
pillow==10.0.0
pandas==2.0.0
python-dotenv==1.0.0
requests==2.31.0
```

---

## ⚙️ Configuration

### 1. 🎨 Prepare Your Template

Place your background image in `templates/template.png` (recommended size: 4320×5400 pixels)

### 2. 📝 Add Your Quotes

Create `quotes/quotes.csv`:

```csv
Quote
"We chase shadows, but what we truly want is the light: real love, pure joy, and the wholeness that comes from within."
"Happiness is not in the things we gather, but in the moments we feel complete—when love flows freely and the heart is at peace."
```

### 3. 🔐 Set Up Environment (for Pixelfed posting)

Create `.env` file:

```env
PIXELFED_ACCESS_TOKEN=eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9...your_token_here
PIXELFED_INSTANCE_URL=https://gram.social
```

---

## 🎯 Usage

### Generate Quotes Only

```bash
python main.py
```

### Generate and Post to Pixelfed

```bash
# Ensure .env file is configured, then run:
python main.py
```

### Sample Output

```
🖼️  Generating quote images...
Generated: output/AtulyaWorld_20260315_We_chase_shadows.png

📤 Posting 1 images to Pixelfed...
---
Processing: AtulyaWorld_20260315_We_chase_shadows.png
  Uploading media with curl...
  ✅ Media uploaded. ID: 10763570
  Creating post...
  ✅ Posted: https://gram.social/@username/123456
```

---

## 🎨 Visual Design Principles

### 🔴 **Red Punctuation**

Every comma, period, dash, and quotation mark appears in passionate red, creating:

- Visual rhythm and breathing points
- Emphasis on the structure of language
- A signature aesthetic for your brand

### ⚪ **White Wisdom**

The words themselves remain pure white, allowing the message to:

- Stand out with clarity
- Create contrast against dark templates
- Let the meaning take center stage

### 📐 **Perfect Balance**

Text is automatically centered both horizontally and vertically, ensuring:

- Professional composition every time
- No awkward spacing
- Consistency across your entire collection

---

## 🌐 Pixelfed Integration

The app seamlessly integrates with Pixelfed's Mastodon-compatible API:

1. **Upload** - Images are uploaded to your Pixelfed instance
2. **Format** - Posts include the quote and hashtags
3. **Public** - Posts are set to public visibility
4. **Secure** - Tokens stored in `.env`, never in code

### Sample Post Format

```
"We chase shadows, but what we truly want is the light: real love, pure joy, and the wholeness that comes from within."

#tboc #AtulyaWorld
```

---

## 🛠️ Technical Deep Dive

### Text Rendering Engine

The core algorithm processes text character-by-character:

```python
# Simplified logic
for char in word:
    if char in string.punctuation:
        draw in RED
    else:
        draw in WHITE
```

### Intelligent Word Wrapping

```python
# Measures each word and builds lines that fit
if current_width + space_width + word_width > max_width:
    start_new_line()
else:
    add_to_current_line()
```

### Perfect Centering

```python
# Calculates total text height, then centers
text_height = calculate_text_height()
start_y = (IMAGE_HEIGHT - text_height) // 2
```

---

## 🎯 Perfect For

| Use Case                  | Why It Works                       |
| ------------------------- | ---------------------------------- |
| 🧘 **Spiritual Teachers** | Share wisdom with artistic flair   |
| 📚 **Authors & Poets**    | Visualize your words beautifully   |
| 💼 **Brands**             | Consistent, professional aesthetic |
| 🎨 **Artists**            | Combine typography with visuals    |
| 🌱 **Coaches**            | Inspire followers daily            |
| 📖 **Quote Collectors**   | Build a stunning archive           |

---

## 🤝 Contributing

We welcome contributions! Here's how:

1. 🍴 Fork the repository
2. 🌿 Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. 💾 Commit changes (`git commit -m 'Add AmazingFeature'`)
4. 📤 Push to branch (`git push origin feature/AmazingFeature`)
5. 🎯 Open a Pull Request

---

## 📜 License

Distributed under the MIT License. See `LICENSE` for more information.

---

## 🙏 Acknowledgments

- **Gold Beard** - For the profound words that inspired this project
- **Pixelfed** - For the wonderful decentralized platform
- **Pillow** - For the incredible image processing library
- **You** - For sharing wisdom with the world

---

<div align="center">

### 🌟 **Made with ❤️ for those who share wisdom** 🌟

**[Start Creating](#-quick-start) • [Report Bug](https://github.com/yourusername/atulya-quote-generator/issues) • [Request Feature](https://github.com/yourusername/atulya-quote-generator/issues)**

---

### Every great quote deserves a beautiful canvas
