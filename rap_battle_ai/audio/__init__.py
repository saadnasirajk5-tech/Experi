"""
RAP BATTLE AI - Audio Package
==========================
Audio processing for TTS and beats.
"""

from rap_battle_ai.audio.tts import KokoroTTS, get_tts
from rap_battle_ai.audio.beats import BeatProcessor, AudioMixer, get_beat_processor, get_audio_mixer

__all__ = [
    "KokoroTTS",
    "get_tts", 
    "BeatProcessor",
    "AudioMixer",
    "get_beat_processor",
    "get_audio_mixer"
]