"""
RAP BATTLE AI - Video Generator
=================================
Generates video with animated waveform and karaoke subtitles using MoviePy.
"""

import os
import tempfile
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import numpy as np
from moviepy.editor import (
    AudioFileClip, 
    CompositeVideoClip,
    ConcatenateVideoclips,
    TextClip,
    ColorClip,
    ImageClip,
    VideoFileClip
)
from moviepy.video.fx.all import (
    resize,
    mirror_x,
    fadein,
    fadeout,
    loop
)
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from PIL import Image


# Color scheme for video
VIDEO_COLORS = {
    "background": "#0A0A0F",
    "text": "#FFFFFF",
    "accent_pink": "#FF0080",
    "accent_purple": "#7928CA",
    "accent_green": "#00FF88",
    "waveform_a": "#FF0080",
    "waveform_b": "#00FF88",
}


class WaveformGenerator:
    """Generates animated waveform visualization."""
    
    def __init__(self):
        """Initialize waveform generator."""
        
        self.fig: Optional[plt.Figure] = None
        self.ax = None
    
    def create_waveform_animation(
        self,
        audio_path: str,
        output_path: str,
        duration: float = 5.0,
        color: str = VIDEO_COLORS["accent_pink"],
        bars: int = 32
    ) -> str:
        """
        Create animated waveform.
        
        Args:
            audio_path: Path to audio file
            output_path: Output GIF path
            duration: Animation duration in seconds
            color: Waveform bar color
            bars: Number of bars
            
        Returns:
            Path to output GIF
        """
        
        # Try to load audio
        try:
            import soundfile as sf
            audio_data, sample_rate = sf.read(audio_path)
            if len(audio_data.shape > 1):
                audio_data = audio_data[:, 0]  # Mono
        except Exception as e:
            print(f"Could not load audio: {e}")
            # Generate synthetic waveform
            audio_data = np.random.randn(int(sample_rate * duration)) * 0.1
            sample_rate = 22050
        
        # Create figure
        self.fig, self.ax = plt.subplots(figsize=(12, 4))
        
        # Hide axes
        self.ax.set_aspect('equal')
        self.ax.axis('off')
        
        # Set background
        self.fig.patch.set_facecolor(VIDEO_COLORS["background"])
        self.ax.set_facecolor(VIDEO_COLORS["background"])
        
        # Create bar positions
        x_pos = np.linspace(0, 10, bars)
        
        # Animation update function
        def update(frame):
            self.ax.clear()
            self.ax.axis('off')
            
            # Generate bar heights from audio
            frame_idx = int(frame / (duration * 30) * len(audio_data))
            if frame_idx < len(audio_data):
                segment = audio_data[max(0, frame_idx - bars):frame_idx]
                if len(segment) < bars:
                    heights = np.random.rand(bars) * 0.5
                else:
                    heights = np.abs(segment[-bars:]) * 10
                    
                # Downsample
                heights = heights[::max(1, len(heights) // bars)][:bars]
            else:
                heights = np.random.rand(bars) * 0.3
            
            # Color gradient
            colors = [color] * len(heights)
            
            # Draw bars
            self.ax.bar(x_pos[:len(heights)], heights, color=colors, width=0.3)
            
            # Style
            self.ax.set_ylim(0, 1)
            self.ax.set_xlim(-0.5, 10.5)
        
        # Create animation
        fps = 30
        frames = int(duration * fps)
        
        anim = FuncAnimation(
            self.fig, 
            update, 
            frames=frames,
            interval=1000/fps,
            blit=True
        )
        
        # Save as GIF
        anim.save(output_path, writer='pillow', fps=fps)
        plt.close(self.fig)
        
        return output_path
    
    def create_static_waveform(
        self,
        audio_path: str,
        output_path: str,
        color: str = VIDEO_COLORS["accent_pink"],
        bars: int = 32
    ) -> str:
        """Create a static waveform image."""
        
        try:
            import soundfile as sf
            audio_data, _ = sf.read(audio_path)
            if len(audio_data.shape) > 1:
                audio_data = audio_data[:, 0]
        except Exception:
            audio_data = np.random.randn(22050) * 0.1
        
        # Downsample to bars
        segment = audio_data[:bars * 10]
        heights = np.abs(segment.reshape(-1, 10).mean(axis=1))
        
        # Create figure
        fig, ax = plt.subplots(figsize=(12, 4))
        ax.set_aspect('equal')
        ax.axis('off')
        fig.patch.set_facecolor(VIDEO_COLORS["background"])
        ax.set_facecolor(VIDEO_COLORS["background"])
        
        x_pos = np.linspace(0, 10, bars)
        
        ax.bar(x_pos, heights, color=color, width=0.3)
        ax.set_ylim(0, max(heights) * 1.2)
        ax.set_xlim(-0.5, 10.5)
        
        plt.tight_layout()
        plt.savefig(output_path, facecolor=VIDEO_COLORS["background"])
        plt.close()
        
        return output_path


class VideoGenerator:
    """
    Generates complete rap battle video.
    
    Features:
    - Animated waveform
    - Karaoke subtitles
    - Avatar placeholders
    - Full video assembly
    """
    
    def __init__(self):
        """Initialize video generator."""
        
        self.waveform_gen = WaveformGenerator()
        self.temp_dir = tempfile.mkdtemp()
    
    def generate_video(
        self,
        lyrics_a: str,
        lyrics_b: str,
        audio_path: str,
        output_path: str,
        persona_a_name: str = "Rapper A",
        persona_b_name: str = "Rapper B",
        duration: int = 60,
        width: int = 1080,
        height: int = 1920  # Vertical video for TikTok/Reels
    ) -> str:
        """
        Generate complete rap battle video.
        
        Args:
            lyrics_a: Lyrics for rapper A
            lyrics_b: Lyrics for rapper B
            audio_path: Path to combined audio
            output_path: Output video path
            persona_a_name: Name of rapper A
            persona_b_name: Name of rapper B
            duration: Video duration in seconds
            width: Video width
            height: Video height
            
        Returns:
            Path to output video
        """
        
        # Create background
        bg = ColorClip(size=(width, height), color=self._hex_to_rgb(VIDEO_COLORS["background"]))
        bg = bg.set_duration(duration)
        
        # Create title
        title = TextClip(
            f"BATTLE: {persona_a_name} vs {persona_b_name}",
            fontsize=60,
            color=VIDEO_COLORS["text"],
            font="Arial-Bold"
        ).set_position(('center', 50)).set_duration(duration)
        
        # Create waveform visualization
        waveform_path = str(Path(self.temp_dir) / "waveform.gif")
        try:
            self.waveform_gen.create_static_waveform(
                audio_path,
                waveform_path,
                color=VIDEO_COLORS["accent_pink"],
                bars=32
            )
        except Exception as e:
            print(f"Could not create waveform: {e}")
            waveform_path = None
        
        if waveform_path and Path(waveform_path).exists():
            waveform = ImageClip(waveform_path).set_duration(duration)
            waveform = waveform.resize(height=200)
            waveform = waveform.set_position(('center', height // 2))
        
        # Create lyrics display (karaoke style)
        lyrics_a_clip = self._create_lyrics_clip(lyrics_a, VIDEO_COLORS["waveform_a"], height // 2 - 200)
        lyrics_b_clip = self._create_lyrics_clip(lyrics_b, VIDEO_COLORS["waveform_b"], height // 2 + 200)
        
        # Load audio
        try:
            audio = AudioFileClip(audio_path)
        except Exception as e:
            print(f"Could not load audio: {e}")
            # Create silent audio
            from moviepy.editor import AudioClip
            audio = AudioClip(lambda t: 0, duration=duration, fps=44100)
        
        # Composite all
        clips = [bg, title]
        
        if waveform_path and Path(waveform_path).exists():
            clips.append(waveform)
        
        clips.extend([lyrics_a_clip, lyrics_b_clip])
        
        final = CompositeVideoClip(clips)
        final = final.set_audio(audio)
        
        # Write video
        final.write_videofile(output_path, fps=30, codec='libx264')
        
        return output_path
    
    def _create_lyrics_clip(
        self,
        lyrics: str,
        color: str,
        y_position: int
    ) -> TextClip:
        """Create lyrics text clip with wrap."""
        
        lines = lyrics.split('\n')
        formatted = '\n'.join(lines[:4])  # Max 4 lines visible
        
        return TextClip(
            formatted,
            fontsize=40,
            color=color,
            font="Arial",
            align="center"
        ).set_position(('center', y_position)).set_duration(10)
    
    def _hex_to_rgb(self, hex_color: str) -> Tuple[int, int, int]:
        """Convert hex color to RGB tuple."""
        
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
    
    def generate_simple_video(
        self,
        audio_path: str,
        output_path: str,
        title: str = "RAP BATTLE",
        lyrics: str = ""
    ) -> str:
        """Generate a simple video (fallback)."""
        
        try:
            # Load audio
            audio = AudioFileClip(audio_path)
            duration = audio.duration
            
            # Create simple background
            width, height = 1080, 1920
            bg = ColorClip(size=(width, height), color=(10, 10, 15))
            bg = bg.set_duration(duration)
            
            # Add title
            title_clip = TextClip(
                title,
                fontsize=80,
                color=VIDEO_COLORS["accent_pink"],
                font="Arial-Bold"
            ).set_position(('center', 200)).set_duration(duration)
            
            # Add lyrics if provided
            lyrics_clip = None
            if lyrics:
                lyrics_clip = TextClip(
                    lyrics,
                    fontsize=40,
                    color=VIDEO_COLORS["text"],
                    font="Arial"
                ).set_position(('center', height // 2)).set_duration(duration)
            
            # Compose
            clips = [bg, title_clip]
            if lyrics_clip:
                clips.append(lyrics_clip)
            
            video = CompositeVideoClip(clips)
            video = video.set_audio(audio)
            
            # Write
            video.write_videofile(output_path, fps=30, codec='libx264')
            
            return output_path
            
        except Exception as e:
            print(f"Video generation failed: {e}")
            
            # Try simpler approach with just audio
            try:
                import subprocess
                result = subprocess.run([
                    'ffmpeg', '-y', '-i', audio_path,
                    '-vf', 'scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2',
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p',
                    output_path
                ], capture_output=True, timeout=60)
                
                if result.returncode == 0:
                    return output_path
            except Exception as e2:
                print(f"FFmpeg also failed: {e2}")
            
            return audio_path  # Return audio as fallback


# Singleton instance
_video_generator: Optional[VideoGenerator] = None


def get_video_generator() -> VideoGenerator:
    """Get the singleton video generator."""
    
    global _video_generator
    if _video_generator is None:
        _video_generator = VideoGenerator()
    return _video_generator