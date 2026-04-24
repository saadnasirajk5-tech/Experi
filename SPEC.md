# RAP BATTLE AI — Generative Audio Debate Arena

## Project Overview

**Project Name:** RapBattle AI  
**Type:** Generative AI Web Application  
**Core Functionality:** Generate AI rap battles between two personas with real facts, wordplay, and rebuttals. Export as 60-second video with bouncing waveform and auto-generated subtitles.  
**Target Users:** Content creators, social media users, developers who want to create viral AI rap battles  
**Platform:** Web (React UI), Google Colab, HuggingFace Spaces

---

## Technical Architecture

### Stack
- **Frontend:** React + Vite + TailwindCSS + Framer Motion
- **Backend:** Python (FastAPI) for audio/video processing
- **AI Agents:** PydanticAI + DSPy for rap generation with rebuttal learning
- **TTS:** Kokoro TTS (free, high quality)
- **Audio Processing:** pydub for beat layering
- **Video Generation:** MoviePy + Matplotlib for animated waveforms
- **Fact-Checking:** RAG index (Wikipedia + custom docs)
- **Deployment:** HuggingFace Spaces, Google Colab compatible

---

## UI/UX Specification

### Color Palette
- **Primary:** #FF0080 (Hot Pink)
- **Secondary:** #7928CA (Electric Purple)
- **Accent:** #00FF88 (Neon Green)
- **Background Dark:** #0A0A0F
- **Background Light:** #14141F
- **Text Primary:** #FFFFFF
- **Text Secondary:** #A0A0B0
- **Warning:** #FF4444
- **Success:** #00FF88

### Typography
- **Headings:** "Bebas Neue", sans-serif
- **Body:** "Inter", sans-serif  
- **Monospace:** "JetBrains Mono", monospace
- **Logo/Rap Text:** "Permanent Marker", cursive

### Layout Structure

#### Header
- Logo with neon glow effect
- Navigation: Home | Create Battle | Gallery | About
- Dark glass morphism background

#### Hero Section (Home)
- Large animated title with gradient
- Two AI rapper avatars bouncing
- "Start Battle" CTA button with pulse animation
- Floating musical notes background

#### Create Battle Section
- Persona A selector (dropdown with famous personas)
- Persona B selector (dropdown with famous personas)
- Topic input field
- Generate button with loading animation

#### Battle Player Section
- Two animated rapper avatars
- Scrolling lyrics with karaoke highlight
- Play/Pause controls
- Progress bar with waveform
- Download video button
- Share buttons

#### Footer
- Social links
- Credits
- Dark theme

### Animations
- **Buttons:** Scale + glow on hover, pulse on click
- **Cards:** Fade + slide up on enter
- **Lyrics:** Karaoke bounce effect
- **Waveform:** Real-time bouncing bars
- **Background:** Floating particles gradient

---

## Persona Options

### Built-in Personas
1. **Einstein** - Science genius, speaks with facts
2. **Elon Musk** - Tech entrepreneur, talks about Mars/stakes
3. **Shakespeare** - Classic poet, uses flowery language
4. **Your Mom** - Loving but roast-y, uses mom logic
5. **Your Code** - Tech-focused, bugs and syntax roasts
6. **Capitalism** - Money-focused, profit arguments
7. **Socialism** - Collective-focused, equality arguments
8. **Python** - Friendly, indentation jokes
9. **Java** - Enterprise, always running (pun)
10. **Gordon Ramsay** - Angry chef, uses cooking metaphors
11. **Tony Stark** - Genius billionaire, tech roasts
12. **Doja Cat** - Pop star, uses cat metaphors

---

## Functionality Specification

### Core Features

1. **Persona Selection**
   - Dropdown with 12+ personas
   - Custom persona creation (name, traits, voice style)
   - Random vs. Random option

2. **Topic Input**
   - Free text topic
   - Suggested topics for quick start

3. **Rap Generation (PydanticAI + DSPy)**
   - Verse generation with flow pattern
   - Ad-lib placement
   - Rebuttal system (DSPy learns from previous bars)
   - Fact verification via RAG

4. **Voice Synthesis (Kokoro TTS)**
   - Two distinct voices per persona
   - Pitch shifting for variety
   - Speed adjustment

5. **Beat Layering (pydub)**
   - Royalty-free beats from Freesound
   - Auto-sync to BPM
   - Volume mixing

6. **Video Generation (MoviePy)**
   - Animated waveform (matplotlib)
   - Karaoke subtitles
   - AI portrait avatars (IP-Adapter)
   - 60-second max export

7. **Web UI**
   - Voice selection
   - Topic input
   - Shareable player
   - Gallery of generated battles

### User Flow
1. User selects Persona A and B
2. User enters topic
3. System generates 2-4 verses each
4. Fact-checker verifies claims
5. TTS synthesizes vocals
6. Beat is layered
7. Video is assembled
8. User can preview, download, or share

---

## File Structure

```
/home/saad/Desktop/Experi/
├── SPEC.md
├── requirements.txt
├── rap_battle_ai/
│   ├── __init__.py
│   ├── main.py              # FastAPI backend
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── rapper.py       # PydanticAI rapper agent
│   │   ├── optimizer.py  # DSPy optimizer
│   │   └── fact_checker.py
│   ├── audio/
│   │   ├── __init__.py
│   │   ├── tts.py        # Kokoro TTS
│   │   ├── beats.py      # Beat processing
│   │   └── mixer.py     # Audio mixing
│   ├── video/
│   │   ├── __init__.py
│   │   ├── generator.py # MoviePy video
│   │   └── waveform.py  # Matplotlib animation
│   ├── data/
│   │   ├── personas.py  # Persona definitions
│   │   ├── beats/       # Beat files
│   │   └── knowledge/   # RAG index
│   └── ui/
│       ├── index.html   # React entry
│       ├── package.json
│       ├── vite.config.js
│       ├── tailwind.config.js
│       ├── postcss.config.js
│       ├── index.html
│       └── src/
│           ├── main.jsx
│           ├── App.jsx
│           ├── index.css
│           ├── components/
│           │   ├── Header.jsx
│           │   ├── Hero.jsx
│           │   ├── BattleCreator.jsx
│           │   ├── BattlePlayer.jsx
│           │   ├── PersonaSelector.jsx
│           │   └── LyricsDisplay.jsx
│           └── hooks/
│               └── useBattle.js
├── run.sh                # Launch script
├── run_colab.py          # Colab compatible version
└── README.md             # Detailed guide
```

---

## Acceptance Criteria

### Must Have
- [ ] User can select two personas and topic
- [ ] System generates rap verses with rebuttals
- [ ] Fact-checking verifies claims
- [ ] TTS synthesizes vocals with two voices
- [ ] Beats layer under vocals
- [ ] Video exports with waveform and subtitles
- [ ] Beautiful dark UI with neon accents
- [ ] Works on Google Colab
- [ ] Deploys to HuggingFace Spaces

### Nice to Have
- [ ] Custom persona creation
- [ ] Voice cloning
- [ ] Gallery of shared battles
- [ ] Social sharing
- [ ] Real-time voice preview

---

## API Keys Required

- ** Optional:** OpenAI API key (for GPT-4 via PydanticAI)
- ** Alternative:** Use free Ollama or HuggingFace Inference API
- **Kokoro:** Built-in, no API key needed
- **Freesound:** Free tier accounts available

---

## Google Colab Setup

1. Mount Google Drive
2. Install dependencies
3. Run backend server
4. Use ngrok for tunnel
5. Access UI via tunnel URL

---

## HuggingFace Spaces Setup

1. Create Space from repo
2. Add secrets (API keys if needed)
3. Deploy automatically
4. Space includes:
   - FastAPI backend
   - React UI
   - All dependencies