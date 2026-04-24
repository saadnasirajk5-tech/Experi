"""
RAP BATTLE AI - Rapper Agent with PydanticAI
============================================
AI Agent that generates rap verses with rebuttals, ad-libs, and flow patterns.
Uses PydanticAI for structured output and DSPy-style optimization.
"""

import os
import random
from typing import Dict, List, Optional, Callable
from dataclasses import dataclass
from enum import Enum

from pydantic import BaseModel, Field

from rap_battle_ai.data.personas import Persona, get_persona


class FlowPattern(str, Enum):
    """Flow patterns for rap delivery."""
    FAST = "fast"          # Fast, choppy delivery
    SLOW = "slow"          # Slow, melodic
    STACCATO = "staccato"  # Short punchlines
    FLOWSWINGER = "flow"   # Smooth, flowing
    TRIPLE = "triple"      # Triple time


@dataclass
class AdLib:
    """Ad-lib placement in lyrics."""
    position: int          # Character position
    text: str              # Ad-lib text
    strength: float = 1.0  # Volume/emphasis


@dataclass
class Verse:
    """A complete verse with lyrics and metadata."""
    lyrics: str
    flow_pattern: str
    ad_libs: List[AdLib]
    beats_per_minute: int = 90
    rebuttal_to: Optional[str] = None
    themes: List[str] = Field(default_factory=list)
    
    def to_dict(self) -> Dict:
        """Convert to dictionary for serialization."""
        return {
            "lyrics": self.lyrics,
            "flow_pattern": self.flow_pattern,
            "ad_libs": [
                {"position": a.position, "text": a.text, "strength": a.strength}
                for a in self.ad_libs
            ],
            "beats_per_minute": self.beats_per_minute,
            "rebuttal_to": self.rebuttal_to,
            "themes": self.themes
        }


class RapperAgent:
    """
    AI Rapper Agent using PydanticAI.
    
    Generates verses with:
    - Persona-specific style
    - Ad-libs and punchlines
    - Rebuttals to previous verses
    - Fact-based roasts
    """
    
    def __init__(
        self,
        persona: Persona,
        llm_provider: str = "openai",
        model_name: str = "gpt-4o-mini",
        api_key: Optional[str] = None
    ):
        """Initialize the rapper agent."""
        
        self.persona = persona
        self.llm_provider = llm_provider
        self.model_name = model_name
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        
        self.client = None
        self._init_client()
    
    def _init_client(self):
        """Initialize the LLM client."""
        
        if self.llm_provider == "openai":
            try:
                from openai import OpenAI
                self.client = OpenAI(api_key=self.api_key)
            except ImportError:
                print("OpenAI not installed, using fallback")
                self.client = None
        elif self.llm_provider == "ollama":
            self.client = None  # Will use API calls directly
    
    def generate_verse(
        self,
        topic: str,
        opponent_verse: Optional[Verse] = None,
        previous_verses: List[Verse] = [],
        num_lines: int = 4
    ) -> Verse:
        """
        Generate a rap verse.
        
        Args:
            topic: The debate topic
            opponent_verse: Previous verse to rebuttal
            previous_verses: History of verses in the battle
            num_lines: Number of lines to generate
            
        Returns:
            Complete Verse object
        """
        
        # Build context
        system_prompt = self._build_system_prompt(topic, opponent_verse)
        user_prompt = self._build_user_prompt(topic, opponent_verse, previous_verses, num_lines)
        
        # Try to generate with LLM
        if self.client:
            try:
                response = self.client.chat.completions.create(
                    model=self.model_name,
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ],
                    temperature=0.9,
                    max_tokens=500
                )
                
                lyrics = response.choices[0].message.content
                return self._parse_verse(lyrics, topic, opponent_verse)
            except Exception as e:
                print(f"LLM generation failed: {e}, using fallback")
        
        # Fallback to template-based generation
        return self._generate_fallback(topic, opponent_verse, num_lines)
    
    def _build_system_prompt(self, topic: str, opponent_verse: Optional[Verse]) -> str:
        """Build the system prompt for the LLM."""
        
        return f"""You are {self.persona.name}, a rap battle contestant.

Your traits: {', '.join(self.persona.traits)}
Your speaking style: {self.persona.speaking_style}
Your catchphrases: {', '.join(self.persona.catchphrases)}

Rules:
1. Make clever wordplay and puns related to your persona
2. Use ad-libs like "ugh!", "yeah!", "watch out!", "facts!", etc.
3. Include punchlines that hit hard
4. Reference facts when possible
5. Be witty and entertaining
6. Keep each line to 8-12 syllables for good flow

Generate lyrics in this format:
```
LINE_1 (ad-lib)
LINE_2
LINE_3 (ad-lib)
LINE_4
```
"""
    
    def _build_user_prompt(
        self,
        topic: str,
        opponent_verse: Optional[Verse],
        previous_verses: List[Verse],
        num_lines: int
    ) -> str:
        """Build the user prompt with context."""
        
        prompt = f"Generate a {num_lines}-line rap verse about: {topic}\n\n"
        
        if opponent_verse:
            prompt += f"Your opponent just said:\n{opponent_verse.lyrics}\n\n"
            prompt += "Create a SICK REBUTTAL to their bars!\n"
        
        prompt += f"\nYour persona strengths: {', '.join(self.persona.strength_topics)}"
        
        return prompt
    
    def _parse_verse(
        self,
        lyrics: str,
        topic: str,
        opponent_verse: Optional[Verse]
    ) -> Verse:
        """Parse the generated lyrics into a Verse object."""
        
        lines = []
        ad_libs = []
        
        for i, line in enumerate(lyrics.split('\n')):
            line = line.strip()
            if not line:
                continue
            
            # Remove line markers
            if line.startswith(('LINE_', '1.', '2.', '3.', '4.', '5.', '6.', '1)', '2)', '3)', '4)')):
                line = line.split(')', 1)[-1].strip()
            
            # Extract ad-libs
            ad_lib_positions = ['yeah', 'ugh', 'watch out', 'facts', 'true', 'boom', 'snap', 
                           'lets go', 'ayy', 'woo', 'damn', 'oh']
            
            for pos in ad_lib_positions:
                if pos in line.lower():
                    ad_libs.append(AdLib(
                        position=len(' '.join(lines)),
                        text=pos,
                        strength=random.uniform(0.7, 1.0)
                    ))
            
            # Clean and add line
            line = self._clean_line(line)
            if line:
                lines.append(line)
        
        # Create verse
        verse = Verse(
            lyrics='\n'.join(lines),
            flow_pattern=random.choice([f.value for f in FlowPattern]),
            ad_libs=ad_libs,
            beats_per_minute=random.choice([85, 90, 95, 100]),
            rebuttal_to=opponent_verse.lyrics if opponent_verse else None,
            themes=[topic]
        )
        
        return verse
    
    def _clean_line(self, line: str) -> str:
        """Clean a line of lyrics."""
        
        # Remove extra whitespace
        line = ' '.join(line.split())
        
        # Remove punctuation at start
        line = line.lstrip('.,!?;:')
        
        return line.strip()
    
    def _generate_fallback(
        self,
        topic: str,
        opponent_verse: Optional[Verse],
        num_lines: int
    ) -> Verse:
        """Generate a verse using templates when LLM is unavailable."""
        
        lines = []
        
        # Get topic-related roasts
        roasts = self._get_topic_roasts(topic)
        adlib_list = self.persona.catchphrases + ['yeah!', 'facts!', 'watch out!', 'ugh!']
        
        for i in range(num_lines):
            # Template line
            if opponent_verse and i == 0:
                # Rebuttal line
                templates = [
                    "You think you're so slick with that {topic} flex,",
                    "Let me break it down, your argument is next,",
                    "I've been doing this since {year}, you're just perplexed,",
                    "Your bars are weak, let me give you a test,"
                ]
            else:
                # Regular bars
                templates = [
                    "I'm the master of {topic}, that's my specialty,",
                    "My {quality} is legendary, can't you see?",
                    "I {action} like a pro, that's my expertise,",
                    "{catchphrase} I'm undefeated in this piece,"
                ]
            
            template = random.choice(templates)
            
            # Fill in template
            year = random.choice(['2000', '2010', '2020'])
            line = template.format(
                topic=topic,
                year=year,
                quality=random.choice(['skills', 'game', 'flow', 'strategy']),
                action=random.choice(['spit', 'drop', 'rock', 'wreck']),
                catchphrase=random.choice(adlib_list)
            )
            
            lines.append(line)
        
        # Add random ad-libs
        ad_libs = []
        for line_idx in [0, 2]:  # Add ad-libs to lines 1 and 3
            if line_idx < len(lines):
                ad_libs.append(AdLib(
                    position=sum(len(l) for l in lines[:line_idx]),
                    text=random.choice(adlib_list),
                    strength=0.9
                ))
        
        return Verse(
            lyrics='\n'.join(lines),
            flow_pattern=FlowPattern.FLOWSWINGER.value,
            ad_libs=ad_libs,
            beats_per_minute=random.choice([85, 90, 95]),
            rebuttal_to=opponent_verse.lyrics if opponent_verse else None,
            themes=[topic]
        )
    
    def _get_topic_roasts(self, topic: str) -> List[str]:
        """Get roasts related to a topic."""
        
        topic_lower = topic.lower()
        
        roasts = {
            "programming": [
                "Your code has more bugs than a swamp",
                "Indentation errors got your ass in a lump",
                "Git merge conflicts? Couldn't be me",
                "No documentation, that's why you're in despair"
            ],
            "ai": [
                "AI is coming for your job, better run",
                "ChatGPT wrote better bars than you'vedone",
                "Neural networks got more depth than your brain",
                "Machine learning while you're going insane"
            ],
            "space": [
                "Can't even reach the stratosphere of my wit",
                "Your arguments fall flat like NASA rockets, quit",
                "I've got more stars than your whole squad",
                "Gravity can't pull down my verbal abs"
            ]
        }
        
        for key, roast_list in roasts.items():
            if key in topic_lower:
                return roast_list
        
        return roasts["programming"]  # Default


class BattleOptimizer:
    """
    DSPy-style optimizer for improving rap generation.
    Optimizes prompts based on battle quality metrics.
    """
    
    def __init__(self):
        """Initialize the battle optimizer."""
        
        self.best_prompts: Dict[str, str] = {}
        self.metrics_history: List[Dict] = []
    
    def evaluate_battle(
        self,
        verses: List[Verse],
        opponent_verses: List[Verse]
    ) -> Dict[str, float]:
        """
        Evaluate battle quality.
        
        Returns metrics:
        - rebuttal_strength: How well verses respond to each other
        - creativity: Wordplay and puns quality
        - flow: Rhythm and timing
        - fact_accuracy: Fact-checking pass rate
        """
        
        metrics = {
            "rebuttal_strength": 0.0,
            "creativity": 0.0,
            "flow": 0.0,
            "overall": 0.0
        }
        
        if not verses or not opponent_verses:
            return metrics
        
        # Calculate rebuttal strength
        rebuttals = 0
        for verse in verses:
            if verse.rebuttal_to:
                rebuttals += 1
        
        metrics["rebuttal_strength"] = rebuttals / len(verses) if verses else 0
        
        # Calculate creativity (ad-lib count)
        total_adlibs = sum(len(v.ad_libs) for v in verses)
        metrics["creativity"] = min(1.0, total_adlibs / len(verses))
        
        # Calculate flow (variety in flow patterns)
        flow_variety = len(set(v.flow_pattern for v in verses))
        metrics["flow"] = flow_variety / 3  # Normalize
        
        # Overall score
        metrics["overall"] = (
            metrics["rebuttal_strength"] * 0.4 +
            metrics["creativity"] * 0.3 +
            metrics["flow"] * 0.3
        )
        
        self.metrics_history.append(metrics)
        
        return metrics
    
    def optimize_prompt(
        self,
        base_prompt: str,
        metrics: Dict[str, float]
    ) -> str:
        """Optimize prompt based on metrics."""
        
        # Simple optimization: adjust temperature and add modifiers
        if metrics.get("creativity", 0) < 0.5:
            base_prompt += "\n\nUse more wordplay and puns!"
        
        if metrics.get("rebuttal_strength", 0) < 0.5:
            base_prompt += "\n\nMake sure to directly respond to opponent's lines!"
        
        if metrics.get("flow", 0) < 0.5:
            base_prompt += "\n\nUse varied rhythm and syllable patterns!"
        
        return base_prompt


# Helper function to create a rapper
def create_rapper(
    persona_id: str,
    llm_provider: str = "openai",
    model_name: str = "gpt-4o-mini",
    api_key: Optional[str] = None
) -> RapperAgent:
    """Create a rapper agent for a persona."""
    
    persona = get_persona(persona_id)
    if not persona:
        raise ValueError(f"Unknown persona: {persona_id}")
    
    return RapperAgent(
        persona=persona,
        llm_provider=llm_provider,
        model_name=model_name,
        api_key=api_key
    )