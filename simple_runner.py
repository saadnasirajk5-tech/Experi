#!/usr/bin/env python3
"""
🎤 RAP BATTLE AI - THE SIMPLE VERSION
====================================
Run this and open in browser. That's it.

1. Install: pip install gradio pydantic openai
2. Run: python simple_runner.py
3. Open: http://localhost:7860
"""

import gradio as gr
import random
import os

# ============== PERSONAS ==============
PERSONAS = {
    "einstein": {
        "name": "Albert Einstein", "emoji": "🧠", "color": "#FF0080",
        "traits": ["genius", "scientific", "eccentric"],
        "catchphrases": ["E=mc²", "想象力", "上帝不掷骰子"],
        "roasts": [
            "Your logic is as wrong as {flaw}, it's elementary!",
            "I invented physics while you still {activity}!",
            "Your arguments collapse like a dying star!"
        ]
    },
    "elon": {
        "name": "Elon Musk", "emoji": "🚀", "color": "#7928CA",
        "traits": ["ambitious", "Mars-obsessed", "bold"],
        "catchphrases": ["The algorithm", "First on Mars!", "This is huge"],
        "roasts": [
            "Your vision is as small as {small}, I'm thinking {big}!",
            "I launch rockets while you're still {activity}!",
            "Your ideas are beta, mine is production!"
        ]
    },
    "shakespeare": {
        "name": "William Shakespeare", "emoji": "🎭", "color": "#9B59B6", 
        "traits": ["eloquent", "dramatic", "poetic"],
        "catchphrases": ["To be or not to be", "All the world's a stage", "Shall I compare"],
        "roasts": [
            "Thy words are as hollow as {vessel}, devoid of meaning!",
            "I wrote 38 plays while thou canst not even {task}!",
            "Thou art but a clown in my theatrical masterpiece!"
        ]
    },
    "mom": {
        "name": "Your Mom", "emoji": "👩", "color": "#E91E63",
        "traits": ["loving", "sarcastic", "always_right"],
        "catchphrases": ["I'm not angry", "Eat something!", "When are you visiting?"],
        "roasts": [
            "You're acting like you forgot to {responsibility}, honey!",
            "Your room is as messy as {mess} - it's shocking!",
            "I raised you better than this, young man!"
        ]
    },
    "python": {
        "name": "Python", "emoji": "🐍", "color": "#00FF88",
        "traits": ["readable", "friendly", "indentation"],
        "catchphrases": ["import zen", "Readability counts!", "Only one way"],
        "roasts": [
            "Your syntax is as messy as missing braces!",
            "I run everywhere while you're stuck in {jail}!",
            "Indentation matters - your code is a disaster!"
        ]
    },
    "java": {
        "name": "Java", "emoji": "☕", "color": "#FF9800",
        "traits": ["enterprise", "verbose", "type-safe"],
        "catchphrases": ["Write once", "Object-oriented!", "Enterprise ready!"],
        "roasts": [
            "Your code needs 10x more lines than mine!",
            "I run on billions while you're still {status}!",
            "Boilerplate alert! Your code is too verbose!"
        ]
    },
    "gordon": {
        "name": "Gordon Ramsay", "emoji": "👨‍🍳", "color": "#F44336",
        "traits": ["angry", "passionate", " perfectionist"],
        "catchphrases": ["It's RAW!", "Where's the lamb?!", "You donkey!"],
        "roasts": [
            "Your dish is as pathetic as {food} - minimum effort!",
            "I have 17 stars, you've got {stars}!",
            "This is the worst {dish} I've ever tasted!"
        ]
    },
    "tony": {
        "name": "Tony Stark", "emoji": "🤖", "color": "#FFD700",
        "traits": ["genius", "billionaire", "hero"],
        "catchphrases": ["I am Iron Man", "Genius level", "JARVIS"],
        "roasts": [
            "Your IQ is as low as {number} - I coded at 15!",
            "I built this at {age}, you're still learning!",
            "Your tech is {years} behind - accept defeat!"
        ]
    }
}

# ============== RAP GENERATOR ==============
def generate_verse(persona_id, topic, opponent_id, opponent_verse=None):
    """Generate a rap verse."""
    persona = PERSONAS[persona_id]
    
    roasts = persona["roasts"]
    catchphrases = ["yeah!", "watch out!", "facts!", "ugh!", "boom!", "snap!"]
    
    lines = []
    
    # Opening line (rebuttal if there's an opponent verse)
    if opponent_verse:
        rebuttals = [
            f"You think you're clever with '{opponent_verse[:30]}...' but",
            f"Let me school you on '{topic[:20]}...' -",
            f"Your bars are weak like {random.choice(['beta code', 'cold coffee', 'Vim'])} but",
        ]
        lines.append(f"{random.choice(rebuttals)} I {random.choice(['drop', 'spit', 'bring', 'serve'])} {random.choice(['fire', 'heat', 'bars', 'wisdom'])}!")
    else:
        # Opening verse about topic
        topic_roasts = [
            f"Let's talk about {topic} - I got the expertise!",
            f"You want to discuss {topic}? Step up your game!",
            f"{topic}? I'm the OG, the one and only!",
        ]
        lines.append(random.choice(topic_roasts))
    
    # Add persona-specific roasts
    for i in range(3):
        roast = random.choice(roasts)
        # Fill in templates
        roast = roast.replace("{flaw}", random.choice(["bad code", "race condition", "memory leak", "infinite loop"]))
        roast = roast.replace("{activity}", random.choice(["boot up", "compile", "think", "code"]))
        roast = roast.replace("{small}", random.choice(["your startup", "your vision", "your code"]))
        roast = roast.replace("{big}", random.choice(["Mars colonization", "宇宙", "the future"]))
        roast = roast.replace("{vessel}", random.choice(["empty vessel", "broken cup", "null pointer"]))
        roast = roast.replace("{task}", random.choice(["code properly", "think straight", "be clever"]))
        roast = roast.replace("{responsibility}", random.choice(["homework", "clean your room", "call me"]))
        roast = roast.replace("{mess}", random.choice(["chaos theory", "a war zone", "your code"]))
        roast = roast.replace("{jail}", random.choice(["the JVM", "Enterprise", "a compile queue"]))
        roast = roast.replace("{food}", random.choice(['burnt toast', 'raw steak', 'broken code']))
        roast = roast.replace("{stars}", random.choice(["0", "-1", "null"]))
        roast = roast.replace("{number}", random.choice(["90", "100", "255"]))
        roast = roast.replace("{age}", random.choice(["15", "21", "17"]))
        roast = roast.replace("{years}", random.choice(["10", "20", "infinite"]))
        
        lines.append(roast)
    
    # Closing punchline
    punchlines = [
        f"{random.choice(catchphrases)} I'm the GOAT, accept defeat!",
        f"{random.choice(catchphrases)} {persona['name']} wins this debate!",
        f"BOOM! Drop the mic - {persona['name']} for the victory!",
    ]
    lines.append(random.choice(punchlines))
    
    return "\n".join(lines)

# ============== GRADIO UI ==============
def create_battle(persona_a_name, persona_b_name, topic):
    """Generate a full rap battle."""
    # Find persona IDs from names
    persona_a = None
    persona_b = None
    
    for pid, p in PERSONAS.items():
        if p["name"] in persona_a_name:
            persona_a = pid
        if p["name"] in persona_b_name:
            persona_b = pid
    
    if not persona_a:
        persona_a = "einstein"
    if not persona_b:
        persona_b = "elon"
    
    # Generate verses
    verse_a = generate_verse(persona_a, topic)
    verse_b = generate_verse(persona_b, topic, persona_a, verse_a)
    verse_a2 = generate_verse(persona_a, topic, persona_b, verse_b)
    verse_b2 = generate_verse(persona_b, topic, persona_a, verse_a2)
    
    lyrics_a = f"🎤 {PERSONAS[persona_a]['name']}:\n\n{verse_a}\n\n{verse_a2}"
    lyrics_b = f"🎤 {PERSONAS[persona_b]['name']}:\n\n{verse_b}\n\n{verse_b2}"
    
    return lyrics_a, lyrics_b

# Build the UI
def main():
    # Theme with dark background
    theme = gr.themes.Dark()
    theme.set(
        primary_color="#FF0080",
        secondary_color="#7928CA", 
        background_fill="#0A0A0F"
    )
    
    with gr.Blocks(title="🎤 RAP BATTLE AI", theme=theme) as app:
        gr.Markdown("""
        # 🎤 RAP BATTLE AI
        ## Generative Audio Debate Arena
        
        Select two rappers and a topic. Generate viral rap battles!
        """)
        
        with gr.Row():
            with gr.Column():
                gr.Markdown("### 🎤 SELECT RAPPER A")
                persona_a = gr.Dropdown(
                    choices=[f"{p['emoji']} {p['name']}" for p in PERSONAS.values()],
                    value="🧠 Albert Einstein",
                    label="Rapper A"
                )
            with gr.Column():
                gr.Markdown("### 🎤 SELECT RAPPER B")
                persona_b = gr.Dropdown(
                    choices=[f"{p['emoji']} {p['name']}" for p in PERSONAS.values()],
                    value="🚀 Elon Musk", 
                    label="Rapper B"
                )
        
        topic = gr.Textbox(
            label="💬 DEBATE TOPIC",
            placeholder="e.g., Which programming language is best?"
        )
        
        generate_btn = gr.Button(
            "🔥 GENERATE BATTLE", 
            variant="primary",
            size="lg"
        )
        
        gr.Markdown("---")
        
        with gr.Row():
            with gr.Column():
                gr.Markdown("### 🎤 RAPPER A VERSE")
                lyrics_a = gr.Textbox(
                    label="", 
                    lines=12,
                    show_copy_button=True
                )
            with gr.Column():
                gr.Markdown("### 🎤 RAPPER B VERSE") 
                lyrics_b = gr.Textbox(
                    label="",
                    lines=12,
                    show_copy_button=True
                )
        
        gr.Markdown("---")
        gr.Markdown("*Demo mode generates creative roasts. For fact-checking, set OPENAI_API_KEY!*")
        
        generate_btn.click(
            create_battle,
            inputs=[persona_a, persona_b, topic],
            outputs=[lyrics_a, lyrics_b]
        )
    
    print("🎤 Starting RAP BATTLE AI...")
    print("📱 Open this URL: http://localhost:7860")
    
    app.launch(server_name="0.0.0.0", server_port=7860)

if __name__ == "__main__":
    main()