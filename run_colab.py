"""
RAP BATTLE AI - Google Colab Version
==================================
Run RAP BATTLE AI in Google Colab.

Setup:
1. Open this notebook in Google Colab
2. Run all cells
3. Use the displayed URLs to access the UI

API Keys:
- OpenAI: Set in the cell below, or leave empty for demo mode
- Kokoro: Will use fallback TTS if not provided
"""

import os
import subprocess
import sys
import time
import threading
from pathlib import Path


def run_command(cmd, capture=True):
    """Run a shell command."""
    result = subprocess.run(
        cmd, 
        shell=True, 
        capture_output=capture, 
        text=True
    )
    return result.stdout if capture else None


def install_dependencies():
    """Install all dependencies."""
    print("📦 Installing dependencies...")
    
    # Core packages
    packages = [
        "fastapi>=0.109.0",
        "uvicorn[standard]>=0.27.0", 
        "python-multipart>=0.0.6",
        "pydantic>=2.5.3",
        "pydub>=0.25.1",
        "numpy>=1.26.0",
        "moviepy>=1.0.3",
        "matplotlib>=3.8.0",
        "pillow>=10.2.0",
        "python-dotenv>=1.0.0",
        "tqdm>=4.66.0",
        "requests>=2.31.0",
        "faiss-cpu>=1.7.4",
        "sentence-transformers>=2.5.0",
        "gradio>=4.19.0",
    ]
    
    for pkg in packages:
        print(f"Installing {pkg}...")
        subprocess.run([sys.executable, "-m", "pip", "install", pkg], capture_output=True)
    
    print("✅ Dependencies installed!")


def setup_ngrok():
    """Setup ngrok for external access."""
    try:
        from pyngrok import ngrok
    except ImportError:
        print("Installing pyngrok...")
        subprocess.run([sys.executable, "-m", "pip", "install", "pyngrok"], capture_output=True)
        from pyngrok import ngrok
    
    # Set ngrok token if you have one
    # ngrok.set_auth_token("YOUR_TOKEN_HERE")
    
    return ngrok


def start_server():
    """Start the FastAPI server."""
    import uvicorn
    from rap_battle_ai.main import app
    
    # Update CORS for Colab
    from fastapi.middleware.cors import CORSMiddleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    uvicorn.run(app, host="0.0.0.0", port=8000)


def start_ui():
    """Start the React UI."""
    # Install dependencies
    os.chdir("/content/rap_battle_ai/ui")
    run_command("npm install")
    
    # Build
    run_command("npm run build")
    
    # Start dev server
    run_command("npm run dev -- --host 0.0.0.0")


def create_colab_app():
    """Create a Gradio app for Colab."""
    import gradio as gr
    from rap_battle_ai.agents import create_rapper
    
    # Available personas
    PERSONAS = [
        ("einstein", "Albert Einstein 🧠"),
        ("elon", "Elon Musk 🚀"),
        ("shakespeare", "William Shakespeare 🎭"),
        ("mom", "Your Mom 👩"),
        ("code", "Your Code 🐛"),
        ("python", "Python 🐍"),
        ("java", "Java ☕"),
        ("gordon", "Gordon Ramsay 👨‍🍳"),
    ]
    
    # Topics
    TOPICS = [
        "Which programming language is best?",
        "Is AI going to take over the world?",
        "Capitalism vs Socialism",
        "Elon vs NASA",
        "Python vs Java",
    ]
    
    def generate_battle(persona_a, persona_b, topic):
        """Generate a rap battle."""
        try:
            # Create rappers
            rapper_a = create_rapper(persona_a)
            rapper_b = create_rapper(persona_b)
            
            # Generate verses
            verse_a = rapper_a.generate_verse(topic)
            verse_b = rapper_b.generate_verse(topic, opponent_verse=verse_a)
            
            # Add some more verses
            verse_a2 = rapper_a.generate_verse(topic, opponent_verse=verse_b)
            verse_b2 = rapper_b.generate_verse(topic, opponent_verse=verse_a2)
            
            # Combine
            lyrics_a = verse_a.lyrics + "\n\n" + verse_a2.lyrics
            lyrics_b = verse_b.lyrics + "\n\n" + verse_b2.lyrics
            
            return lyrics_a, lyrics_b
            
        except Exception as e:
            return f"Error: {str(e)}", "Try again!"
    
    # Create Gradio interface
    with gr.Blocks(title="RAP BATTLE AI", theme=gr.themes.Something()) as app:
        gr.Markdown("# 🎤 RAP BATTLE AI")
        gr.Markdown("Generate AI rap battles with two personas!")
        
        with gr.Row():
            with gr.Column():
                persona_a = gr.Dropdown(
                    choices=[p[1] for p in PERSONAS],
                    label="Rapper A",
                    value=PERSONAS[0][1]
                )
            with gr.Column():
                personab_select = gr.Dropdown(
                    choices=[p[1] for p in PERSONAS],
                    label="Rapper B", 
                    value=PERSONAS[1][1]
                )
        
        topic = gr.Textbox(
            label="Topic",
            placeholder="Enter your debate topic..."
        )
        
        generate_btn = gr.Button("🔥 Generate Battle")
        
        with gr.Row():
            with gr.Column():
                gr.Markdown("### Rapper A")
                lyrics_a = gr.Textbox(label="Lyrics A", lines=10)
            with gr.Column():
                gr.Markdown("### Rapper B")
                lyrics_b = gr.Textbox(label="Lyrics B", lines=10)
        
        generate_btn.click(
            generate_battle,
            inputs=[persona, persona_b, topic],
            outputs=[lyrics_a, lyrics_b]
        )
    
    return app


# Main execution
if __name__ == "__main__":
    print("""
    ╔═══════════════════════════════════════════╗
    ║     🎤 RAP BATTLE AI - COLAB EDITION 🎤    ║
    ╚═══════════════════════════════════════════╝
    """)
    
    # Install dependencies
    install_dependencies()
    
    # Create working directory
    os.chdir("/content")
    Path("/content/rap_battle_ai").mkdir(exist_ok=True)
    
    # Copy files (you would need to upload them)
    # For now, we'll create a simple Gradio app
    
    print("""
    📱 To use this in Colab:
    
    1. Upload the rap_battle_ai/ folder to /content/
    2. Or use the Gradio interface below:
    """)
    
    # Create Gradio app (simplified version)
    try:
        import gradio as gr
        from rap_battle_ai.agents import create_rapper
        
        # Demo function (no API key needed)
        def demo_battle(persona_a_name, persona_b_name, topic):
            # Map names to IDs
            person_ids = {
                "Albert Einstein 🧠": "einstein",
                "Elon Musk 🚀": "elon", 
                "William Shakespeare 🎭": "shakespeare",
                "Your Mom 👩": "mom",
                "Your Code 🐛": "code",
                "Python 🐍": "python",
                "Java ☕": "java",
                "Gordon Ramsay 👨‍🍳": "gordon",
            }
            
            persona_a = person_ids.get(persona_a_name, "einstein")
            persona_b = person_ids.get(persona_b_name, "elon")
            
            try:
                rapper_a = create_rapper(persona_a)
                rapper_b = create_rapper(persona_b)
                
                verse_a = rapper_a.generate_verse(topic)
                verse_b = rapper_b.generate_verse(topic, opponent_verse=verse_a)
                verse_a2 = rapper_a.generate_verse(topic, opponent_verse=verse_b)
                verse_b2 = rapper_b.generate_verse(topic, opponent_verse=verse_a2)
                
                lyrics_a = f"🎤 {persona_a_name}:\n\n{verse_a.lyrics}\n\n{verse_a2.lyrics}"
                lyrics_b = f"🎤 {persona_b_name}:\n\n{verse_b.lyrics}\n\n{verse_b2.lyrics}"
                
                return lyrics_a, lyrics_b
            except Exception as e:
                return f"Error: {str(e)}", "Try again!"
        
# Personas list for dropdown
    personas_list = [
        "Albert Einstein 🧠",
        "Elon Musk 🚀", 
        "William Shakespeare 🎭",
        "Your Mom 👩",
        "Your Code 🐛",
        "Python 🐍",
        "Java ☕",
        "Gordon Ramsay 👨‍🍳",
    ]
        
        with gr.Blocks(title="RAP BATTLE AI", theme=gr.themes.Dark()) as demo:
            gr.Markdown("""
            # 🎤 RAP BATTLE AI
            
            Generate AI rap battles with two personas!
            Select two rappers and enter a topic to start.
            """)
            
            with gr.Row():
                with gr.Column():
                    persona_a = gr.Dropdown(
                        choices=personas,
                        label="🎤 Rapper A",
                        value=personas[0]
                    )
                with gr.Column():
                    persona_b = gr.Dropdown(
                        choices=persons,
                        label="🎤 Rapper B", 
                        value=personas[1]
                    )
            
            topic = gr.Textbox(
                label="💬 Debate Topic",
                placeholder="e.g., Which programming language is best?"
            )
            
            generate_btn = gr.Button("🔥 GENERATE BATTLE", variant="primary")
            
            with gr.Row():
                with gr.Column():
                    gr.Markdown("### 🎤 RAPPER A")
                    lyrics_a = gr.Textbox(label="Lyrics", lines=8)
                with gr.Column():
                    gr.Markdown("### 🎤 RAPPER B")
                    lyrics_b = gr.Textbox(label="Lyrics", lines=8)
            
            generate_btn.click(
                demo_battle,
                inputs=[persona, persona_b, topic],
                outputs=[lyrics_a, lyrics_b]
            )
        
        # Launch
        print("🚀 Launching Gradio interface...")
        demo.launch(server_name="0.0.0.0", server_port=7860)
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("""
        📋 Manual setup:
        
        1. Upload rap_battle_ai/ folder to /content/
        2. Run: python -m rap_battle_ai.main
        3. Access via the generated URL
        """)