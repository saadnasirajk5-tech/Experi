"""
RAP BATTLE AI - Beat Processing
=============================
Handles beat loading, processing, and layering for rap battles.
"""

import os
import random
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import numpy as np
from pydub import AudioSegment
from pydub.generators import Sine


# Beat configurations
BEATS = {
    "trap": {
        "bpm": 140,
        "description": "Hard-hitting trap beat",
        "patterns": ["boombap", "drill", "trap"]
    },
    "boombap": {
        "bpm": 90,
        "description": "Classic 90s East Coast boom bap",
        "patterns": ["boom", "bap"]
    },
    "drill": {
        "bpm": 134,
        "description": "UK/US Drill beat",
        "patterns": ["drill", "plug"]
    },
    "lofi": {
        "bpm": 75,
        "description": "Chill lo-fi hip hop",
        "patterns": ["chill", "lofi"]
    },
    "gangsta": {
        "bpm": 95,
        "description": "G-funk gangsta rap",
        "patterns": ["gfunk", "gangsta"]
    },
    "conscious": {
        "bpm": 85,
        "description": "Conscious rap beat",
        "patterns": ["conscious", "jazzy"]
    },
}


class BeatProcessor:
    """
    Processes and mixes beats for rap battles.
    
    Features:
    - Multiple beat styles
    - BPM matching
    - Beat synchronization
    - Layer mixing
    """
    
    def __init__(self, beats_dir: str = "data/beats"):
        """
        Initialize beat processor.
        
        Args:
            beats_dir: Directory containing beat files
        """
        
        self.beats_dir = Path(beats_dir)
        self.beats_dir.mkdir(parents=True, exist_ok=True)
        
        # Current beat
        self.current_beat: Optional[AudioSegment] = None
        self.current_bpm: int = 90
        self.current_style: str = "boombap"
        
        # Sample beats (will use synthesized if no files)
        self._load_or_create_beats()
    
    def _load_or_create_beats(self):
        """Load existing beats or create synthetic ones."""
        
        # Check for beat files
        beat_files = list(self.beats_dir.glob("*.wav")) + list(self.beats_dir.glob("*.mp3"))
        
        if beat_files:
            print(f"Found {len(beat_files)} beat files")
            # Could load first one
        else:
            print("No beat files found - using synthetic beats")
    
    def load_beat(
        self,
        style: str = "boombap",
        bpm: Optional[int] = None,
        duration_ms: int = 60000
    ) -> AudioSegment:
        """
        Load or generate a beat.
        
        Args:
            style: Beat style (trap, boombap, drill, etc)
            bpm: Beats per minute (uses style default if not specified)
            duration_ms: Duration in milliseconds
            
        Returns:
            AudioSegment with the beat
        """
        
        beat_config = BEATS.get(style, BEATS["boombap"])
        bpm = bpm or beat_config["bpm"]
        
        self.current_bpm = bpm
        self.current_style = style
        
        # Try loading from file first
        beat_file = self.beats_dir / f"{style}.wav"
        if not beat_file.exists():
            beat_file = self.beats_dir / f"{style}.mp3"
        
        if beat_file.exists():
            try:
                self.current_beat = AudioSegment.from_file(str(beat_file))
                # Extend to duration
                if len(self.current_beat) < duration_ms:
                    self.current_beat = self.current_beat * (duration_ms // len(self.current_beat) + 1)
                return self.current_beat[:duration_ms]
            except Exception as e:
                print(f"Could not load beat file: {e}")
        
        # Generate synthetic beat
        return self._generate_beat(style, bpm, duration_ms)
    
    def _generate_beat(
        self,
        style: str,
        bpm: int,
        duration_ms: int
    ) -> AudioSegment:
        """Generate a synthetic beat."""
        
        # Calculate timing
        beat_duration_ms = 60000 / bpm  # Duration of one beat
        
        # Generate base frequencies based on style
        frequencies = {
            "trap": [40, 45, 50],  # Deep bass
            "boombap": [60, 80, 100],  # Punchy kick
            "drill": [35, 42, 48],  # Dark bass
            "lofi": [150, 200, 250],  # Jazzy
            "gangsta": [55, 65, 75],  # G-funk
            "conscious": [100, 150, 200],  # Conscious
        }
        
        base_freqs = frequencies.get(style, [60, 80, 100])
        
        # Create beat pattern
        beat = AudioSegment.silent(duration=0)
        
        # 4-bar pattern
        for bar in range(4):
            # Kick (beats 1 and 3 in 4/4)
            if bar % 2 == 0:
                # Strong beat - kick
                kick = Sine(base_freqs[0]).to_audio_segment(
                    duration=beat_duration_ms * 0.5,
                    volume=-3.0
                )
                beat += kick
            
            # Hi-hat (every eighth note)
            hihat = Sine(base_freqs[2]).to_audio_segment(
                duration=beat_duration_ms * 0.25,
                volume=-12.0
            )
            beat += hihat
            beat += hihat
        
        # Loop to duration
        beat = beat * (duration_ms // len(beat) + 1)
        
        self.current_beat = beat
        return beat[:duration_ms]
    
    def get_bpm_for_verse(self, verse: 'Verse') -> int:
        """Get appropriate BPM for a verse."""
        
        # Match BPM to flow pattern
        flow_bpm_map = {
            "fast": 120,
            "slow": 70,
            "staccato": 100,
            "flow": 90,
            "triple": 110
        }
        
        return flow_bpm_map.get(verse.flow_pattern, self.current_bpm)
    
    def match_bpm(
        self,
        target_bpm: int,
        beat: AudioSegment
    ) -> AudioSegment:
        """Adjust beat to match target BPM."""
        
        # Calculate speed change
        speed_ratio = target_bpm / self.current_bpm
        
        if abs(speed_ratio - 1.0) > 0.05:
            beat = beat.speedup(playback_speed=speed_ratio)
            self.current_bpm = target_bpm
        
        return beat
    
    def export_beat(
        self,
        output_path: str,
        style: str = "boombap",
        bpm: Optional[int] = None,
        duration_ms: int = 60000
    ):
        """Export a beat to file."""
        
        beat = self.load_beat(style, bpm, duration_ms)
        beat.export(output_path, format="wav")
        
        return output_path


class AudioMixer:
    """
    Mixes vocals with beats.
    
    Features:
    - Beat/vocal mixing
    - Volume adjustment
    - Crossfade
    - Reverb/effects
    """
    
    def __init__(self):
        """Initialize the audio mixer."""
        
        self.default_beat_volume_db: float = -12.0  # -12dB for beat
        self.default_vocal_volume_db: float = -3.0   # -3dB for vocals
    
    def mix_verse_with_beat(
        self,
        vocal_path: str,
        beat: AudioSegment,
        beat_volume_db: float = -12.0,
        vocal_volume_db: float = -3.0,
        fade_in_ms: int = 500,
        fade_out_ms: int = 1000
    ) -> AudioSegment:
        """
        Mix vocal with beat.
        
        Args:
            vocal_path: Path to vocal audio file
            beat: Beat audio segment
            beat_volume_db: Beat volume in dB
            vocal_volume_db: Vocal volume in dB
            fade_in_ms: Fade in duration
            fade_out_ms: Fade out duration
            
        Returns:
            Mixed audio segment
        """
        
        # Load vocal
        try:
            vocal = AudioSegment.from_file(vocal_path)
        except Exception as e:
            print(f"Could not load vocal: {e}")
            return beat
        
        # Match beat to vocal length
        if len(beat) < len(vocal):
            beat = beat * (len(vocal) // len(beat) + 1)
        beat = beat[:len(vocal)]
        
        # Set volumes
        beat = beat.apply_gain(beat_volume_db - self.default_beat_volume_db)
        vocal = vocal.apply_gain(vocal_volume_db - self.default_vocal_volume_db)
        
        # Apply fades
        if fade_in_ms > 0:
            vocal = vocal.fade_in(fade_in_ms)
        if fade_out_ms > 0:
            vocal = vocal.fade_out(fade_out_ms)
        
        # Mix: overlay vocal on beat
        mixed = beat.overlay(vocal)
        
        return mixed
    
    def add_reverb(
        self,
        audio: AudioSegment,
        reverb_amount: float = 0.3
    ) -> AudioSegment:
        """Add reverb effect to audio."""
        
        # Basic reverb using delay (pydub doesn't have native reverb)
        # This is a simple approximation
        delay_ms = 50
        decay = 1 - reverb_amount
        
        # Create delay audio
        delayed = audio - delay_ms
        
        # Simple overlay
        overlay = audio.overlay(delayed * decay)
        
        return overlay
    
    def normalize(
        self,
        audio: AudioSegment,
        target_db: float = -3.0
    ) -> AudioSegment:
        """Normalize audio to target level."""
        
        # Calculate current peak
        peak = audio.dBFS
        
        # Calculate gain needed
        gain = target_db - peak
        
        return audio.apply_gain(gain)
    
    def export_mix(
        self,
        audio: AudioSegment,
        output_path: str,
        format: str = "wav"
    ) -> str:
        """Export mixed audio to file."""
        
        # Normalize before export
        audio = self.normalize(audio)
        
        audio.export(output_path, format=format)
        
        return output_path


# Singleton instances
_beat_processor: Optional[BeatProcessor] = None
_audio_mixer: Optional[AudioMixer] = None


def get_beat_processor() -> BeatProcessor:
    """Get the singleton beat processor."""
    
    global _beat_processor
    if _beat_processor is None:
        _beat_processor = BeatProcessor()
    return _beat_processor


def get_audio_mixer() -> AudioMixer:
    """Get the singleton audio mixer."""
    
    global _audio_mixer
    if _audio_mixer is None:
        _audio_mixer = AudioMixer()
    return _audio_mixer