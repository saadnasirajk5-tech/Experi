# 🎤 RAP BATTLE AI - Generative Audio Debate Arena

<p align="center">
  <img src="https://img.shields.io/badge/version-1.0.0-blue?style=for-the-badge" alt="Version">
  <img src="https://img.shields.io/badge/python-3.10+-green?style=for-the-badge" alt="Python">
  <img src="https://img.shields.io/badge/license-MIT-orange?style=for-the-badge" alt="License">
  <img src="https://img.shields.io/badge/demo-available-red?style=for-the-badge" alt="Demo">
</p>

Generate AI rap battles between any two personas! Two AI voices trade bars with real facts, wordplay, and rebuttals. Export as 60-second videos perfect for TikTok & Reels.

---

## ✨ Features

- **🤖 AI Rap Generation** - PydanticAI agents with DSPy-style optimization for clever rebuttals
- **🎭 12+ Personas** - Einstein, Elon, Shakespeare, Your Mom, Python, Java, Gordon Ramsay, and more
- **🧠 Fact-Checked** - RAG-based fact verification prevents hallucinated disses
- **🎤 Voice Synthesis** - Kokoro TTS with distinct voices for each rapper
- **🎵 Beat Layering** - Multiple beat styles (Boom Bap, Trap, Drill, Lo-Fi)
- **🎬 Video Export** - Animated waveform, karaoke subtitles, 60-second videos
- **📱 Beautiful UI** - Dark theme with neon accents, animations
- **☁️ Colab Ready** - Works in Google Colab
- **🚀 HF Spaces** - Ready to deploy to HuggingFace

---

## 🚀 Quick Start

### 1. Clone & Install

```bash
# Clone the repository
git clone https://github.com/yourusername/rap-battle-ai.git
cd rap-battle-ai

# Install dependencies
pip install -r requirements.txt
```

### 2. Run the App

```bash
# Using the launch script
chmod +x run.sh
./run.sh

# Or manually
python -m rap_battle_ai.main
```

### 3. Open in Browser

Navigate to:
- **Frontend:** http://localhost:5173
- **Backend API:** http://localhost:8000

---

## 🎯 Usage

### Web UI

1. Select **Rapper A** from the dropdown
2. Select **Rapper B** from the dropdown
3. Enter a **debate topic** (or pick a suggested one)
4. Choose a **beat style** (Boom Bap, Trap, etc.)
5. Click **Generate Battle**
6. Watch the rap battle unfold!
7. Download the video or share

### Code Example

```python
from rap_battle_ai.agents import create_rapper

# Create rapper agents
rapper_a = create_rapper("einstein")
rapper_b = create_rapper("elon")

# Generate first verse
topic = "Is AI going to take over the world?"
verse_a = rapper_a.generate_verse(topic)

# Generate rebuttal
verse_b = rapper_b.generate_verse(topic, opponent_verse=verse_a)

# Print lyrics
print(f"🎤 {verse_a.lyrics}")
print(f"🎤 {verse_b.lyrics}")
```

### API

```bash
# Generate a battle
curl -X POST http://localhost:8000/api/generate \
  -H "Content-Type: application/json" \
  -d '{
    "persona_a": "einstein",
    "persona_b": "elon", 
    "topic": "Which programming language is best?",
    "num_verses": 4
  }'
```

---

## 📋 Available Personas

| ID | Name | Description |
|---|------|-------------|
| `einstein` | Albert Einstein 🧠 | Revolutionary physicist |
| `elon` | Elon Musk 🚀 | Tech entrepreneur |
| `shakespeare` | William Shakespeare 🎭 | The Bard |
| `mom` | Your Mom 👩 | Loves you unconditionally |
| `code` | Your Code 🐛 | Spaghetti code personified |
| `capitalism` | Capitalism 💰 | Free market champion |
| `socialism` | Socialism ✊ | Equality advocate |
| `python` | Python 🐍 | Friendly language |
| `java` | Java ☕ | Enterprise language |
| `gordon` | Gordon Ramsay 👨‍🍳 | Angry chef |
| `tony` | Tony Stark 🤖 | Genius billionaire |
| `python_vs_java` | Python vs Java 🐍☕ | The eternal war |

---

## 🎵 Beat Styles

| Style | BPM | Description |
|-------|-----|-------------|
| Boom Bap | 90 | Classic East Coast |
| Trap | 140 | Hard-hitting |
| Drill | 134 | UK/US drill |
| Lo-Fi | 75 | Chill hip hop |
| G-Funk | 95 | Gangsta funk |

---

## 🔑 API Keys (Optional)

The app works in **demo mode** without API keys. For enhanced generation:

```bash
# Set environment variables
export OPENAI_API_KEY="your-key-here"
export KOKORO_API_KEY="your-key-here"  # Optional

# Or create .env file
echo "OPENAI_API_KEY=your-key" > .env
```

### Using Free Alternatives

The app falls back to template-based generation when no API key is provided. You can also use:

- **Ollama** - Run local LLMs
- **HuggingFace Inference** - Free tier API

---

## 🖥️ Google Colab

### Option 1: Use the Simplified App

```python
# In a Colab cell
!pip install gradio pydantic pydub

# Create and launch
import gradio as gr
from rap_battle_ai.agents import create_rapper

def generate_battle(a, b, topic):
    # ... simplified code
    return lyrics_a, lyrics_b

gr.Interface(...).launch()
```

### Option 2: Full Version

1. Upload `rap_battle_ai/` to `/content/`
2. Run cells from `run_colab.py`
3. Access via ngrok URL

---

## 🚀 Deploy to HuggingFace Spaces

### 1. Create Space

```bash
# Install hf tool
pip install huggingface_hub
```

### 2. Create Space on HF

Go to https://huggingface.co/spaces and create a new Space with:
- **SDK:** Gradio
- **License:** MIT

### 3. Push Code

```bash
# Initialize git
git init
git add .
git commit -m "Initial commit"

# Push to HF
git push https://username/spacename.git main
```

### 4. Add Secrets (Optional)

In Space settings:
- `OPENAI_API_KEY` - For GPT-4 generation

---

## 📁 Project Structure

```
rap_battle_ai/
├── agents/
│   ├── __init__.py      # Agent exports
│   ├── rapper.py        # PydanticAI rapper agent
│   └── fact_checker.py  # RAG fact checker
├── audio/
│   ├── __init__.py      # Audio exports
│   ├── tts.py          # Kokoro TTS
│   └── beats.py        # Beat processor
├── video/
│   ├── __init__.py     # Video exports
│   └── generator.py    # MoviePy video gen
├── data/
│   ├── personas.py    # Persona definitions
│   ├── beats/        # Beat files
│   └── knowledge/    # RAG index
├── ui/               # React frontend
│   ├── src/
│   │   ├── components/
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
├── main.py           # FastAPI backend
└── requirements.txt # Dependencies
```

---

## 🔧 Configuration

### Environment Variables

```bash
# .env file
OPENAI_API_KEY=sk-...
KOKORO_API_KEY=your-key
PORT=8000
DEBUG=false
```

### Custom Personas

Add to `data/personas.py`:

```python
"custom_id": Persona(
    id="custom_id",
    name="Custom Name",
    description="Description",
    traits=["trait1", "trait2"],
    speaking_style="style",
    voice_id="p326",
    # ... etc
)
```

---

## 🎨 UI Customization

### Colors

Edit `tailwind.config.js`:

```javascript
// Change the primary color
colors: {
  primary: "#FF0080",  // Hot pink
  secondary: "#7928CA",  // Purple
  accent: "#00FF88",  // Neon green
}
```

### Avatars

Add to `ui/src/components/`:
- Replace emoji avatars with actual images in `BattleCreator.jsx`

---

## 🐛 Troubleshooting

### No Audio Generated

1. Install ffmpeg: `apt install ffmpeg`
2. Check TTS service is running
3. Try demo mode

### Video Export Fails

1. Install moviepy dependencies
2. Use simple fallback: FFmpeg-only export

### API Errors

1. Check API key is set
2. Try demo mode (no key needed)
3. Check rate limits

---

## 📝 License

MIT License - See LICENSE file.

---

## 🙏 Acknowledgments

- [PydanticAI](https://github.com/pydanticai/pydantic-ai) - AI Agent framework
- [Kokoro](https://github.io/remscope/kokoro) - TTS
- [MoviePy](https://zulko.github.io/moviepy/) - Video processing
- [Framer Motion](https://www.framer.com/motion/) - React animations

---

## 🚀 Coming Soon

- [ ] Voice cloning
- [ ] Custom beat upload  
- [ ] Gallery & sharing
- [ ] Social features
- [ ] More personas
- [ ] Real-time voice preview

---

<div align="center">

**Made with ❤️ by RAP BATTLE AI**

[GitHub](httpsgithub.com/yourusername/rap-battle-ai) • [Demo](https://demo.rapbattle.ai) • [Discord](https://discord.gg/rapbattleai)

</div>