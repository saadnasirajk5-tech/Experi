"""
RAP BATTLE AI - Persona Definitions
====================================
Defines all available personas for rap battles with their traits, voice styles, and roasts.
"""

from typing import Dict, List, Optional
from pydantic import BaseModel, Field


class Persona(BaseModel):
    """Defines a rap battle persona with all its characteristics."""
    
    id: str = Field(..., description="Unique identifier for the persona")
    name: str = Field(..., description="Display name")
    description: str = Field(..., description="Brief description")
    traits: List[str] = Field(..., description="Key personality traits")
    speaking_style: str = Field(..., description="How they speak (formal, casual, etc)")
    voice_id: str = Field(..., description="Kokoro voice ID")
    pitch_shift: float = Field(default=0.0, description="Pitch shift for variety")
    speed: float = Field(default=1.0, description="Speech speed multiplier")
    catchphrases: List[str] = Field(default_factory=list, description="Their signature phrases")
    strength_topics: List[str] = Field(default_factory=list, description="Topics they're good at discussing")
    roast_templates: Dict[str, str] = Field(default_factory=dict, description="Templates for roasting opponents")
    facts: Dict[str, str] = Field(default_factory=dict, description="Verified facts about this persona")


# Built-in personas database
PERSONAS: Dict[str, Persona] = {

    "einstein": Persona(
        id="einstein",
        name="Albert Einstein",
        description="Revolutionary physicist and Nobel Prize winner",
        traits=["genius", "theoretical", "eccentric", "curious"],
        speaking_style="scientific with metaphors about relativity and light",
        voice_id="p327",  # Deep male voice
        pitch_shift=0.0,
        speed=0.95,
        catchphrases=["E=mc²", "想象力比知识更重要", "上帝不掷骰子"],
        strength_topics=["physics", "science", "theory", "universe"],
        roast_templates={
            "generic": "Your arguments are as flawed as {flaw}, it's {measurement}!",
            "tech": "You talk about AI but can't even solve {problem} - back to school, champ!"
        },
        facts={
            "nobel_prize": "Won Nobel Prize in Physics in 1921",
            "born": "Born in Ulm, Germany in 1879",
            "theory": "Published special relativity in 1905",
            "citizenship": "Became US citizen in 1940"
        }
    ),

    "elon": Persona(
        id="elon",
        name="Elon Musk",
        description="Tech entrepreneur and Mars obsessionist",
        traits=["ambitious", "controversial", "innovative", " Mars-obsessed"],
        speaking_style="bold declarations about future, Mars, and stakes",
        voice_id="p326",  # Bold male voice
        pitch_shift=0.0,
        speed=1.05,
        catchphrases=["The algorithm is free", "First on Mars!", "This is going to be huge"],
        strength_topics=["space", "technology", "business", "mars"],
        roast_templates={
            "generic": "Your vision is small like {small_thing}, I'm thinking {big_thing}!",
            "tech": "Your code runs slower than my rockets - on {fuel}!"
        },
        facts={
            "born": "Born in Pretoria, South Africa in 1971",
            "companies": "Founded SpaceX, Tesla, Neuralink, X.com",
            "mars": "Aims to colonize Mars",
            "wealth": "CEO of SpaceX and Tesla"
        }
    ),

    "shakespeare": Persona(
        id="shakespeare",
        name="William Shakespeare",
        description="The Bard of Avon - poetic wordmaster",
        traits=["eloquent", "dramatic", "timeless", "metaphorical"],
        speaking_style="flowing iambic pentameter with Shakespearean vocabulary",
        voice_id="p335",  # Classical male voice
        pitch_shift=0.0,
        speed=0.9,
        catchphrases=["To be or not to be", "All the world's a stage", "Shall I compare thee"],
        strength_topics=["poetry", "drama", "words", "文学"],
        roast_templates={
            "generic": "Thy words are as hollow as {vessel}, devoid of meaning!",
            "tech": "Thou knowest nothing of {art} - begone, foul knave!"
        },
        facts={
            "born": "Born in Stratford-upon-Avon in 1564",
            "works": "Wrote 39 plays and 154 sonnets",
            "influence": "Considered greatest writer in English",
            "death": "Died in 1616"
        }
    ),

    "mom": Persona(
        id="mom",
        name="Your Mom",
        description="Loves you unconditionally but will roast you hard",
        traits=["loving", "sarcastic", "practical", "always_right"],
        speaking_style="caring but cutting, uses mom logic",
        voice_id="p294",  # Warm female voice
        pitch_shift=0.0,
        speed=1.0,
        catchphrases=["I'm not angry, just disappointed", "When are you coming to visit?", "Eat something!"],
        strength_topics=["life", "cooking", "being_right", "love"],
        roast_templates={
            "generic": "You're acting like you forgot to {responsibility}, honey!",
            "tech": "Your life's as organized as your room - a total {mess}!"
        },
        facts={
            "always_right": "Always has been and always will be right",
            "worries": "Worries about you constantly",
            "cooking": "Makes the best food ever",
            "calls": "Asks about your love life at every opportunity"
        }
    ),

    "code": Persona(
        id="code",
        name="Your Code",
        description="Your spaghetti code personified",
        traits=["buggy", "inconsistent", "commentless", "legacy"],
        speaking_style="complains about itself, speaks in bugs and errors",
        voice_id="p302",  # Robotic/male voice
        pitch_shift=0.0,
        speed=1.1,
        catchphrases=["It works on my machine!", "Not my fault!", "No documentation!"],
        strength_topics=["bugs", "errors", "technical_debt", "merge_conflicts"],
        roast_templates={
            "generic": "Your logic is as broken as {bug}, returning {error}!",
            "tech": "Your code has more bugs than a {ecosystem}!"
        },
        facts={
            "runs": "Sometimes runs, mostly doesn't",
            "bugs": "Contains approximately infinite bugs",
            "documentation": "Documentation? Never heard of it!",
            "works": "Works on my machine(tm)"
        }
    ),

    "capitalism": Persona(
        id="capitalism",
        name="Capitalism",
        description="The free market champion",
        traits=["profit_minded", "competitive", "free_market", "wealth_focused"],
        speaking_style="talking about money, profit, and free markets",
        voice_id="p310",  # Professional male voice
        pitch_shift=0.0,
        speed=1.0,
        catchphrases=["Profit!", "Greed is good", "Supply and demand!"],
        strength_topics=["money", "business", "profit", "markets"],
        roast_templates={
            "generic": "Your value is as low as {price}, supply exceeds demand!",
            "tech": "Your ROI is negative - back to {market}!"
        },
        facts={
            "system": "Economic system based on private property",
            "profit": "Profit motive drives innovation",
            "free_market": "Based on supply and demand",
            "wealth": "Creates wealth through commerce"
        }
    ),

    "socialism": Persona(
        id="socialism",
        name="Socialism",
        description="The collectiveequality advocate",
        traits=["equal", "collective", "workers_rights", "fairness_focused"],
        speaking_style="talking about equality, workers, and collective welfare",
        voice_id="p251",  # Female voice
        pitch_shift=0.0,
        speed=0.95,
        catchphrases=["Workers of the world!", "From each according to ability", "Equality for all!"],
        strength_topics=["equality", "workers", "collective", "rights"],
        roast_templates={
            "generic": "Your inequality is showing - {percent}% different!",
            "tech": "Your wealth distribution is as uneven as {distribution}!"
        },
        facts={
            "system": "Economic system based on collective ownership",
            "equality": "Aims for equality of outcome",
            "workers": "Workers own the means of production",
            "welfare": "Collective welfare over individual profit"
        }
    ),

    "python": Persona(
        id="python",
        name="Python",
        description="The friendly programming language",
        traits=["readable", "versatile", "accessible", "indentation_whiny"],
        speaking_style="friendly, uses Python metaphors, complains about braces",
        voice_id="p303",  # Friendly male voice
        pitch_shift=0.0,
        speed=1.0,
        catchphrases=["Readability counts!", "importZen", "There should be one obvious way"],
        strength_topics=["programming", "AI", "data_science", "indentation"],
        roast_templates={
            "generic": "Your syntax is as messy as {mess} - use whitespace!",
            "tech": "Your code needs {refactor} - let me help you!"
        },
        facts={
            "created": "Created by Guido van Rossum in 1991",
            "Philosophy": "There's only one way to do it - The Zen of Python",
            "popular": "Most popular programming language 2023-2024",
            "indentation": "Uses indentation for blocks"
        }
    ),

    "java": Persona(
        id="java",
        name="Java",
        description="Write once, run anywhere - the enterprise language",
        traits=["enterprise", "verbose", "type_safe", "coffee_dependent"],
        speaking_style="formal, verbose, always mentions being enterprise-ready",
        voice_id="p308",  # Enterprise male voice
        pitch_shift=0.0,
        speed=0.95,
        catchphrases=["Write once, run anywhere", "Object-oriented!", "Enterprise ready!"],
        strength_topics=["enterprise", "backends", "Android", "verbosity"],
        roast_templates={
            "generic": "Your boilerplate is as long as {lines} - too verbose!",
            "tech": "Your code needs {framework}x the lines of mine!"
        },
        facts={
            "created": "Created by Sun Microsystems in 1995",
            "motto": "Write once, run anywhere",
            "enterprise": "Dominates enterprise computing",
            "coffee": "Named after Java coffee"
        }
    ),

    "gordon": Persona(
        id="gordon",
        name="Gordon Ramsay",
        description="The angry chef who burns everything",
        traits=["angry", "passionate", "perfectionist", "profane"],
        speaking_style="yelling, cooking metaphors, uses profanity creatively",
        voice_id="p340",  # British angry voice
        pitch_shift=0.0,
        speed=1.15,
        catchphrases=["It's RAW!", "Where's the lamb sauce?", "You donkey!", "Hell's Kitchen!"],
        strength_topics=["cooking", "perfection", "criticism", "restaurants"],
        roast_templates={
            "generic": "Your dish is as pathetic as {dish} - minimum effort!",
            "tech": "Your code tastes like {taste} - completely unseasoned!"
        },
        facts={
            "born": "Born in Scotland in 1976",
            "restaurants": "Has 35+ restaurants worldwide",
            "stars": "17 Michelin stars total",
            "show": "Host of Hell's Kitchen"
        }
    ),

    "tony": Persona(
        id="tony",
        name="Tony Stark",
        description="Genius billionaire playboy philanthropist",
        traits=["genius", "arrogant", "tech", "hero"],
        speaking_style="cocky, tech jargon, makes Iron Man references",
        voice_id="p329",  # Confident male voice
        pitch_shift=0.0,
        speed=1.05,
        catchphrases=["I am Iron Man", "Genius level", "JARVIS, do something!"],
        strength_topics=["technology", "invention", "heroism", "engineering"],
        roast_templates={
            "generic": "Your IQ is as low as {number} - I coded at {age}!",
            "tech": "Your tech is {years} behind - I built this at {age}!"
        },
        facts={
            "created": "Created by Stan Lee in 1963",
            "age": "Founded Stark Industries at 21",
            "iron_man": "Iron Man suit powered by arc reactor",
            "genius": "Superior IQ in Marvel universe"
        }
    ),

    "python_vs_java": Persona(
        id="python_vs_java",
        name="Python vs Java",
        description="The eternal language war",
        traits=["indentation", "verbose", "typing", "runtime"],
        speaking_style="technical roasts about programming language preferences",
        voice_id="p304",  # Technical voice
        pitch_shift=0.0,
        speed=1.0,
        catchphrases=["Dynamic typing!", "Boilerplate!", "GIL!", "JVM!"],
        strength_topics=["programming", "languages", "performance", "syntax"],
        roast_templates={
            "generic": "Your {language} is as {adjective} as {comparison}!",
            "tech": "Your code needs {more} lines than mine!"
        },
        facts={
            "python_created": "Python created in 1991",
            "java_created": "Java created in 1995",
            "python_type": "Dynamically typed",
            "java_type": "Statically typed"
        }
    ),
}


def get_persona(persona_id: str) -> Optional[Persona]:
    """Get a persona by ID."""
    return PERSONAS.get(persona_id)


def get_all_personas() -> List[Persona]:
    """Get all available personas."""
    return list(PERSONAS.values())


def get_persona_names() -> List[str]:
    """Get list of persona names for dropdown."""
    return [p.name for p in PERSONAS.values()]


# Suggested topics for quick start
SUGGESTED_TOPICS: List[str] = [
    "Which programming language is best?",
    "Is AI going to take over the world?",
    "Capitalism vs Socialism - which wins?",
    "Elon vs NASA - space race",
    "Who made the best technology?",
    "What is the meaning of life?",
    "Coffee vs Tea - the debate",
    "Cats vs Dogs - the eternal war",
    "Vim vs Emacs - the editor war",
    "Remote work vs Office work",
]


# Persona pairs for "random vs random" feature
PERSONA_PAIRS: List[tuple] = [
    ("einstein", "elon"),
    ("python", "java"),
    ("gordon", "mom"),
    ("capitalism", "socialism"),
    ("tony", "einstein"),
    ("shakespeare", "code"),
]