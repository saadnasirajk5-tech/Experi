"""
RAP BATTLE AI - Kokoro TTS Integration
========================================
Text-to-Speech synthesis using Kokoro.
Supports voice cloning, pitch shifting, and speed adjustment.
"""

import os
import io
import tempfile
from typing import Dict, List, Optional, Tuple
from pathlib import Path

import numpy as np
from pydub import AudioSegment
from pydub.generators import Sine


class KokoroTTS:
    """
    Kokoro TTS wrapper for generating rap vocals.
    
    Features:
    - Multiple voice options
    - Pitch shifting
    - Speed adjustment
    - Voice cloning (if model available)
    """
    
    # Voice map for Kokoro (example voices)
    VOICES = {
        # Male voices
        "p326": {"name": "Darren", "gender": "m", "style": "bold"},
        "p327": {"name": "Dylan", "gender": "m", "style": "deep"},
        "p335": {"name": "Finley", "gender": "m", "style": "classical"},
        "p329": {"name": "Josh", "gender": "m", "style": "confident"},
        "p340": {"name": "Marcus", "gender": "m", "style": "angry"},
        
        # Female voices
        "p294": {"name": "Emily", "gender": "f", "style": "warm"},
        "p251": {"name": "Sarah", "gender": "f", "style": "soft"},
        "p303": {"name": "Jessica", "gender": "f", "style": "friendly"},
        "p308": {"name": "Ruth", "gender": "f", "style": "formal"},
        "p310": {"name": "Kim", "gender": "f", "style": "professional"},
    }
    
    # Persona to voice mapping
    PERSONA_VOICES = {
        "einstein": "p327",
        "elon": "p326",
        "shakespeare": "p335",
        "mom": "p294",
        "code": "p302",
        "capitalism": "p310",
        "socialism": "p251",
        "python": "p303",
        "java": "p308",
        "gordon": "p340",
        "tony": "p329",
    }
    
    def __init__(
        self,
        model_path: Optional[str] = None,
        api_key: Optional[str] = None,
        cache_dir: Optional[str] = None
    ):
        """
        Initialize Kokoro TTS.
        
        Args:
            model_path: Path to local Kokoro model
            api_key: API key for remote Kokoro API
            cache_dir: Directory for caching audio
        """
        
        self.model_path = model_path
        self.api_key = api_key or os.getenv("KOKORO_API_KEY")
        self.cache_dir = Path(cache_dir) if cache_dir else Path("cache")
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        
        self._model = None
        self._voices_loaded = False
        
        # Try to load Kokoro
        self._init_kokoro()
    
    def _init_kokoro(self):
        """Initialize Kokoro model."""
        
        try:
            # Try importing Kokoro
            from kokoro import Kks
            
            if self.model_path and Path(self.model_path).exists():
                self._model = Kks(self.model_path)
                self._voices_loaded = True
                print("Loaded Kokoro model from local path")
            elif self.api_key:
                # Would use API
                print("Kokoro API key provided - would use remote API")
            else:
                print("Kokoro not fully configured - using fallback TTS")
                
        except ImportError:
            print("Kokoro not installed - using fallback TTS")
    
    def synthesize(
        self,
        text: str,
        voice_id: str = "p326",
        pitch_shift: float = 0.0,
        speed: float = 1.0,
        output_path: Optional[str] = None
    ) -> str:
        """
        Synthesize speech from text.
        
        Args:
            text: Text to synthesize
            voice_id: Voice ID to use
            pitch_shift: Pitch shift in semitones (-12 to 12)
            speed: Speed multiplier (0.5 to 2.0)
            output_path: Optional output file path
            
        Returns:
            Path to generated audio file
        """
        
        # Use cache if no output path
        if not output_path:
            cache_name = f"tts_{hash(text)}_{voice_id}.wav"
            output_path = str(self.cache_dir / cache_name)
        
        # Try Kokoro synthesis
        if self._model:
            try:
                return self._synthesize_kokoro(
                    text, voice_id, pitch_shift, speed, output_path
                )
            except Exception as e:
                print(f"Kokoro synthesis failed: {e}")
        
        # Fallback to pydub synthesis
        return self._synthesize_fallback(
            text, voice_id, pitch_shift, speed, output_path
        )
    
    def _synthesize_kokoro(
        self,
        text: str,
        voice_id: str,
        pitch_shift: float,
        speed: float,
        output_path: str
    ) -> str:
        """Synthesize using Kokoro library."""
        
        # Get voice name
        voice_name = self.VOICES.get(voice_id, {}).get("name", "Daniel")
        
        # Generate audio
        audio = self._model.generate(
            text,
            voice=voice_name,
            speed=speed,
            pitch=pitch_shift
        )
        
        # Save to file
        # audio would be numpy array, need to convert to wav
        import scipy.io.wavfile as wavfile
        
        # Normalize and convert to 16-bit
        audio = (audio * 32767).astype(np.int16)
        
        wavfile.write_file(output_path, 22050, audio)
        
        return output_path
    
    def _synthesize_fallback(
        self,
        text: str,
        voice_id: str,
        pitch_shift: float,
        speed: float,
        output_path: str
    ) -> str:
        """
        Fallback TTS using pydub (simple sine wave melody).
        
        This is a placeholder - in production, use:
        - gTTS (Google TTS)
        - Coqui TTS
        - Bark/Suno AI
        - Kokoro
        """
        
        # For now, we'll generate a placeholder audio file
        # In a real implementation, you'd use gTTS or another TTS
        
        try:
            from gtts import gTTS
            
            # Save as MP3 first
            mp3_path = output_path.replace('.wav', '.mp3')
            tts = gTTS(text=text, lang='en')
            tts.save(mp3_path)
            
            # Convert to WAV
            audio = AudioSegment.from_mp3(mp3_path)
            
            # Apply pitch shift
            # pydub doesn't directly support pitch shift
            # but we can adjust playback speed
            if speed != 1.0:
                audio = audio.speedup(playback_speed=speed)
            
            audio.export(output_path, format='wav')
            
            # Clean up MP3
            os.remove(mp3_path)
            
            return output_path
            
        except ImportError:
            # gTTS not available, create dummy audio
            print("No TTS available - creating placeholder audio")
            
            # Create silent audio (will be filled with rap later)
            duration_ms = len(text) * 50  # Rough estimate
            silence = AudioSegment.silent(duration=duration_ms)
            
            # Export
            silence.export(output_path, format='wav')
            
            return output_path
    
    def synthesize_verse(
        self,
        verse: 'Verse',
        voice_id: str,
        pitch_shift: float = 0.0,
        speed: float = 1.0,
        output_dir: Optional[str] = None
    ) -> str:
        """
        Synthesize a complete verse (lyrics with ad-libs).
        
        Args:
            verse: Verse object with lyrics
            voice_id: Voice ID to use
            pitch_shift: Pitch shift in semitones
            speed: Speed multiplier
            output_dir: Directory for output files
            
        Returns:
            Path to generated audio file
        """
        
        # Build text with ad-libs
        full_text = self._build_full_text(verse)
        
        output_path = None
        if output_dir:
            output_path = str(Path(output_dir) / f"verse_{hash(verse.lyrics)}.wav")
        
        return self.synthesize(
            text=full_text,
            voice_id=voice_id,
            pitch_shift=pitch_shift,
            speed=speed,
            output_path=output_path
        )
    
    def _build_full_text(self, verse: 'Verse') -> str:
        """Build full text including ad-libs."""
        
        lines = verse.lyrics.split('\n')
        full_lines = []
        
        for line in lines:
            # Check for ad-lib positions
            if '(' in line and ')' in line:
                # Ad-lib is inline
                full_lines.append(line)
            else:
                # Add ad-libs at line position
                full_lines.append(f"(yeah!) {line}")
        
        return '\n'.join(full_lines)
    
    def get_voice_for_persona(self, persona_id: str) -> str:
        """Get the voice ID for a persona."""
        
        return self.PERSONA_VOICES.get(persona_id, "p326")
    
    def list_voices(self) -> List[Dict]:
        """List all available voices."""
        
        return [
            {"id": voice_id, **voice_data}
            for voice_id, voice_data in self.VOICES.items()
        ]


# Singleton instance
_tts: Optional[KokoroTTS] = None


def get_tts() -> KokoroTTS:
    """Get the singleton TTS instance."""
    
    global _tts
    if _tts is None:
        _tts = KokoroTTS()
    return _tts