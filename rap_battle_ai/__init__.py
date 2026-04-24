"""
RAP BATTLE AI
============
Generative Audio Debate Arena - Create AI rap battles!

This package provides:
- PydanticAI rapper agents with DSPy-style optimization
- Fact-checking with RAG
- Kokoro TTS for voice synthesis
- Beat processing with pydub
- Video generation with MoviePy

Usage:
    from rap_battle_ai.agents import create_rapper
    
    rapper = create_rapper("einstein")
    verse = rapper.generate_verse("Is AI going to take over?")
    print(verse.lyrics)
"""

__version__ = "1.0.0"
__author__ = "RAP BATTLE AI Team"

from rap_battle_ai.data.personas import PERSONAS, get_persona, get_all_personas, SUGGESTED_TOPICS

__all__ = [
    "PERSONAS",
    "get_persona", 
    "get_all_personas",
    "SUGGESTED_TOPICS",
    "__version__"
]