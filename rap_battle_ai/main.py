"""
RAP BATTLE AI - FastAPI Backend
============================
REST API for generating rap battles.
"""

import os
import io
import json
import tempfile
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, StreamingResponse
from pydantic import BaseModel
import uvicorn

from rap_battle_ai.agents import create_rapper, RapperAgent, Verse
from rap_battle_ai.audio import get_tts, get_beat_processor, get_audio_mixer
from rap_battle_ai.video import get_video_generator
from rap_battle_ai.data.personas import PERSONAS, get_all_personas


# Initialize FastAPI app
app = FastAPI(
    title="RAP BATTLE AI API",
    description="Generate AI rap battles with two voices",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request models
class GenerateRequest(BaseModel):
    """Request to generate a rap battle."""
    persona_a: str
    persona_b: str
    topic: str
    num_verses: int = 4
    beat_style: str = "boombap"
    generate_video: bool = True


class GenerateResponse(BaseModel):
    """Response with generated battle data."""
    lyrics_a: str
    lyrics_b: str
    audio_path: Optional[str] = None
    video_path: Optional[str] = None
    duration: int
    personas: dict


# Health check
@app.get("/")
def root():
    """Root endpoint."""
    return {
        "name": "RAP BATTLE AI API",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


# Get available personas
@app.get("/personas")
def get_personas():
    """Get all available personas."""
    personas = get_all_personas()
    return {
        "personas": [
            {
                "id": p.id,
                "name": p.name,
                "description": p.description,
                "traits": p.traits,
                "voice_id": p.voice_id
            }
            for p in personas
        ]
    }


# Get persona details
@app.get("/personas/{persona_id}")
def get_persona(persona_id: str):
    """Get details for a specific persona."""
    from rap_battle_ai.data.personas import get_persona as get_persona_data
    
    persona = get_persona_data(persona_id)
    if not persona:
        raise HTTPException(status_code=404, detail="Persona not found")
    
    return {
        "id": persona.id,
        "name": persona.name,
        "description": persona.description,
        "traits": persona.traits,
        "speaking_style": persona.speaking_style,
        "voice_id": persona.voice_id,
        "catchphrases": persona.catchphrases,
        "strength_topics": persona.strength_topics,
        "facts": persona.facts
    }


# Generate rap battle
@app.post("/api/generate")
def generate_battle(request: GenerateRequest):
    """Generate a rap battle between two personas."""
    
    print(f"Generating battle: {request.persona_a} vs {request.persona_b}")
    print(f"Topic: {request.topic}")
    
    # Create rapper agents
    try:
        rapper_a = create_rapper(request.persona_a)
        rapper_b = create_rapper(request.persona_b)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Invalid persona: {e}")
    
    # Generate verses in alternation
    verses_a = []
    verses_b = []
    
    # Generate opening verse for A
    verse_a = rapper_a.generate_verse(
        topic=request.topic,
        opponent_verse=None,
        num_lines=request.num_verses
    )
    verses_a.append(verse_a)
    
    # Generate rebuttal from B
    verse_b = rapper_b.generate_verse(
        topic=request.topic,
        opponent_verse=verse_a,
        num_lines=request.num_verses
    )
    verses_b.append(verse_b)
    
    # Generate counter from A
    verse_a_2 = rapper_a.generate_verse(
        topic=request.topic,
        opponent_verse=verse_b,
        previous_verses=verses_a,
        num_lines=request.num_verses
    )
    verses_a.append(verse_a_2)
    
    # Generate final from B
    verse_b_2 = rapper_b.generate_verse(
        topic=request.topic,
        opponent_verse=verse_a_2,
        previous_verses=verses_b,
        num_lines=request.num_verses
    )
    verses_b.append(verse_b_2)
    
    # Combine lyrics
    lyrics_a = '\n'.join([v.lyrics for v in verses_a])
    lyrics_b = '\n'.join([v.lyrics for v in verses_b])
    
    # Get persona info
    from rap_battle_ai.data.personas import get_persona
    persona_a = get_persona(request.persona_a)
    persona_b = get_persona(request.persona_b)
    
    # Estimate duration
    words_a = len(lyrics_a.split())
    words_b = len(lyrics_b.split())
    total_words = words_a + words_b
    duration = min(60, max(15, total_words * 3))  # Rough estimate
    
    return GenerateResponse(
        lyrics_a=lyrics_a,
        lyrics_b=lyrics_b,
        duration=duration,
        personas={
            "a": {"id": request.persona_a, "name": persona_a.name if persona_a else request.persona_a},
            "b": {"id": request.persona_b, "name": persona_b.name if persona_b else request.persona_b}
        }
    )


# Generate audio (optional)
@app.post("/api/generate-audio")
async def generate_audio(lyrics_a: str, lyrics_b: str, beat_style: str = "boombap"):
    """Generate audio for rap battle."""
    
    tts = get_tts()
    beat_processor = get_beat_processor()
    mixer = get_audio_mixer()
    
    # Generate TTS for both verses
    audio_path_a = tts.synthesize(lyrics_a, voice_id="p326")
    audio_path_b = tts.synthesize(lyrics_b, voice_id="p310")
    
    # Load beat
    beat = beat_processor.load_beat(beat_style)
    
    # Mix with beat
    mixed_a = mixer.mix_verse_with_beat(audio_path_a, beat)
    mixed_b = mixer.mix_verse_with_beat(audio_path_b, beat)
    
    # Return audio file paths
    return {
        "audio_a": audio_path_a,
        "audio_b": audio_path_b
    }


# Generate video (optional)
@app.post("/api/generate-video")
async def generate_video(
    lyrics_a: str,
    lyrics_b: str,
    audio_path: str,
    persona_a_name: str = "Rapper A",
    persona_b_name: str = "Rapper B"
):
    """Generate video for rap battle."""
    
    video_gen = get_video_generator()
    
    # Output path
    output_path = tempfile.mktemp(suffix=".mp4")
    
    # Generate video
    video_path = video_gen.generate_simple_video(
        audio_path=audio_path,
        output_path=output_path,
        title=f"BATTLE: {persona_a_name} vs {persona_b_name}",
        lyrics=lyrics_a
    )
    
    return {"video_path": video_path}


# Download file endpoint
@app.get("/api/download/{file_path:path}")
def download_file(file_path: str):
    """Download generated audio/video file."""
    
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    
    return FileResponse(path=file_path, filename=os.path.basename(file_path))


# Run server
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)