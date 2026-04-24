"""
RAP BATTLE AI - Fact Checker with RAG
=====================================
Verifies claims in rap battles against a knowledge base to prevent hallucination.
Uses Wikipedia API and local knowledge index.
"""

import os
import re
import json
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from pathlib import Path
import wikipedia
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np


@dataclass
class Claim:
    """A factual claim that needs verification."""
    
    text: str
    claim_type: str  # "fact", "statistic", "opinion"
    verified: bool = False
    confidence: float = 0.0
    source: Optional[str] = None
    correction: Optional[str] = None


class FactChecker:
    """Verifies claims in rap lyrics using RAG and Wikipedia."""
    
    def __init__(self, knowledge_dir: str = "data/knowledge"):
        """Initialize the fact checker with knowledge base."""
        
        self.knowledge_dir = Path(knowledge_dir)
        self.knowledge_dir.mkdir(parents=True, exist_ok=True)
        
        # Load sentence transformer for semantic search
        self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
        
        # Initialize knowledge index
        self.index: Optional[faiss.IndexFlatLw] = None
        self.knowledge_texts: List[str] = []
        self.knowledge_metadata: List[Dict] = []
        
        # Load or build knowledge base
        self._load_or_build_index()
        
        # Set Wikipedia language
        wikipedia.set_lang("en")
    
    def _load_or_build_index(self):
        """Load existing index or build new one."""
        
        # Check if index exists
        index_file = self.knowledge_dir / "knowledge.index"
        texts_file = self.knowledge_dir / "knowledge_texts.json"
        
        if index_file.exists() and texts_file.exists():
            try:
                self.index = faiss.read_index(str(index_file))
                with open(texts_file, 'r') as f:
                    data = json.load(f)
                    self.knowledge_texts = data['texts']
                    self.knowledge_metadata = data['metadata']
                print(f"Loaded knowledge base with {len(self.knowledge_texts)} entries")
            except Exception as e:
                print(f"Could not load index: {e}, building new one")
                self._build_knowledge_base()
        else:
            self._build_knowledge_base()
    
    def _build_knowledge_base(self):
        """Build the knowledge base from Wikipedia and local facts."""
        
        print("Building knowledge base...")
        
        # Core facts about known personas
        core_facts = [
            # Einstein
            {"entity": "einstein", "fact": "Albert Einstein won the Nobel Prize in Physics in 1921", "source": "Wikipedia"},
            {"entity": "einstein", "fact": "Einstein published the theory of special relativity in 1905", "source": "Wikipedia"},
            {"entity": "einstein", "fact": "Einstein was born in Ulm, Germany in 1879", "source": "Wikipedia"},
            {"entity": "einstein", "fact": "Einstein became a US citizen in 1940", "source": "Wikipedia"},
            {"entity": "einstein", "fact": "Einstein developed the mass-energy equivalence formula E=mc²", "source": "Wikipedia"},
            
            # Elon Musk
            {"entity": "elon", "fact": "Elon Musk was born in Pretoria, South Africa in 1971", "source": "Wikipedia"},
            {"entity": "elon", "fact": "Musk founded SpaceX in 2002", "source": "Wikipedia"},
            {"entity": "elon", "fact": "Musk became CEO of Tesla in 2008", "source": "Wikipedia"},
            {"entity": "elon", "fact": "SpaceX aims to colonize Mars", "source": "SpaceX website"},
            {"entity": "elon", "fact": "Musk has founded xAI in 2023", "source": "xAI website"},
            
            # Shakespeare
            {"entity": "shakespeare", "fact": "William Shakespeare was born in Stratford-upon-Avon in 1564", "source": "Wikipedia"},
            {"entity": "shakespeare", "fact": "Shakespeare wrote 39 plays and 154 sonnets", "source": "Wikipedia"},
            {"entity": "shakespeare", "fact": "Shakespeare is considered the greatest writer in English", "source": "Wikipedia"},
            {"entity": "shakespeare", "fact": "Shakespeare died in 1616", "source": "Wikipedia"},
            
            # Gordon Ramsay
            {"entity": "gordon", "fact": "Gordon Ramsay was born in Scotland in 1976", "source": "Wikipedia"},
            {"entity": "gordon", "fact": "Ramsay has 35+ restaurants worldwide", "source": "Gordon Ramsay website"},
            {"entity": "gordon", "fact": "Ramsay has 17 Michelin stars total", "source": "Wikipedia"},
            {"entity": "gordon", "fact": "Ramsay hosts Hell's Kitchen", "source": "Wikipedia"},
            
            # Python
            {"entity": "python", "fact": "Python was created by Guido van Rossum in 1991", "source": "Wikipedia"},
            {"entity": "python", "fact": "Python emphasizes code readability", "source": "Python documentation"},
            {"entity": "python", "fact": "Python uses indentation for code blocks", "source": "Python documentation"},
            {"entity": "python", "fact": "Python was the most popular programming language in 2023", "source": "TIOBE index"},
            
            # Java
            {"entity": "java", "fact": "Java was created by Sun Microsystems in 1995", "source": "Wikipedia"},
            {"entity": "java", "fact": "Java motto is Write Once, Run Anywhere", "source": "Wikipedia"},
            {"entity": "java", "fact": "Java dominates enterprise computing", "source": "Various"},
            {"entity": "java", "fact": "Java is named after Java coffee", "source": "Wikipedia"},
            
            # Tony Stark
            {"entity": "tony", "fact": "Tony Stark was created by Stan Lee in 1963", "source": "Marvel"},
            {"entity": "tony", "fact": "Stark founded Stark Industries at age 21", "source": "Marvel canon"},
            {"entity": "tony", "fact": "Iron Man is powered by an arc reactor", "source": "Marvel movies"},
            
            # Programming facts
            {"entity": "programming", "fact": "Git was created by Linus Torvalds in 2005", "source": "Wikipedia"},
            {"entity": "programming", "fact": "JavaScript was created in 10 days in 1995", "source": "Wikipedia"},
            {"entity": "programming", "fact": "Linux was created by Linus Torvalds in 1991", "source": "Wikipedia"},
            {"entity": "programming", "fact": "The first computer bug was found in 1947", "source": "Wikipedia"},
            
            # Technology facts
            {"entity": "tech", "fact": "The iPhone was released in 2007", "source": "Wikipedia"},
            {"entity": "tech", "fact": "ChatGPT was released in November 2022", "source": "OpenAI"},
            {"entity": "tech", "fact": "Bitcoin was created in 2009 by Satoshi Nakamoto", "source": "Bitcoin whitepaper"},
            {"entity": "tech", "fact": "The first AI winter was in the 1970s", "source": "AI history"},
            
            # General facts
            {"entity": "science", "fact": "Light travels at 299,792,458 meters per second", "source": "Physics"},
            {"entity": "science", "fact": "The universe is approximately 13.8 billion years old", "source": "Cosmology"},
            {"entity": "science", "fact": "DNA was discovered by Watson and Crick in 1953", "source": "Biology"},
        ]
        
        # Add more facts from Wikipedia
        self._add_wikipedia_facts(core_facts)
        
        # Build FAISS index
        self._create_index()
        
        # Save knowledge base
        self._save_knowledge_base()
    
    def _add_wikipedia_facts(self, core_facts: List[Dict]):
        """Add more facts from Wikipedia based on core facts."""
        
        # Topics to search
        topics = ["Albert Einstein", "Elon Musk", "William Shakespeare", 
                  "Gordon Ramsay", "Python", "Java", "Tony Stark",
                  "Programming language", "Artificial intelligence"]
        
        for topic in topics:
            try:
                # Search Wikipedia
                results = wikipedia.search(topic)
                if results:
                    page = wikipedia.page(results[0])
                    summary = page.summary
                    
                    # Extract facts from summary
                    sentences = summary.split('. ')
                    for sentence in sentences[:5]:
                        if len(sentence) > 20:
                            core_facts.append({
                                "entity": topic.lower().replace(" ", "_"),
                                "fact": sentence.strip() + ".",
                                "source": "Wikipedia"
                            })
            except Exception as e:
                print(f"Could not fetch Wikipedia for {topic}: {e}")
        
        # Add to knowledge base
        for fact in core_facts:
            self.knowledge_texts.append(fact["fact"])
            self.knowledge_metadata.append({
                "entity": fact.get("entity", "unknown"),
                "source": fact.get("source", "unknown")
            })
    
    def _create_index(self):
        """Create FAISS index for semantic search."""
        
        if not self.knowledge_texts:
            return
        
        # Generate embeddings
        embeddings = self.embedding_model.encode(self.knowledge_texts)
        
        # Create index
        dimension = embeddings.shape[1]
        self.index = faiss.IndexFlatLw(dimension)
        self.index.add(embeddings)
        
        print(f"Created FAISS index with {len(embeddings)} embeddings")
    
    def _save_knowledge_base(self):
        """Save knowledge base to disk."""
        
        if self.index is None:
            return
        
        # Save index
        index_file = self.knowledge_dir / "knowledge.index"
        faiss.write_index(self.index, str(index_file))
        
        # Save texts and metadata
        texts_file = self.knowledge_dir / "knowledge_texts.json"
        with open(texts_file, 'w') as f:
            json.dump({
                "texts": self.knowledge_texts,
                "metadata": self.knowledge_metadata
            }, f)
        
        print(f"Saved knowledge base to {self.knowledge_dir}")
    
    def verify_claim(self, claim_text: str) -> Claim:
        """Verify a single claim against the knowledge base."""
        
        # Clean the claim
        clean_claim = claim_text.strip()
        
        # Search knowledge base
        if self.index is not None:
            query_embedding = self.embedding_model.encode([clean_claim])
            self.index.search(query_embedding, k=3)
            
            # Get results
            distances, indices = self.index.search(query_embedding, k=3)
            
            if len(indices) > 0 and indices[0][0] >= 0:
                best_idx = indices[0][0]
                best_distance = distances[0][0]
                
                # Convert distance to confidence (0-1)
                confidence = max(0, 1 - best_distance)
                
                if confidence > 0.5:
                    return Claim(
                        text=clean_claim,
                        claim_type="fact",
                        verified=True,
                        confidence=confidence,
                        source=self.knowledge_metadata[best_idx].get("source", "Unknown"),
                        correction=None
                    )
        
        # If not found, try Wikipedia
        try:
            # Extract entities from claim
            entities = self._extract_entities(clean_claim)
            
            for entity in entities:
                results = wikipedia.search(entity)
                if results:
                    page = wikipedia.page(results[0])
                    summary = page.summary.lower()
                    
                    # Check if claim relates to Wikipedia content
                    keywords = [w for w in clean_claim.lower().split() if len(w) > 4]
                    for keyword in keywords:
                        if keyword.lower() in summary:
                            return Claim(
                                text=clean_claim,
                                claim_type="fact",
                                verified=True,
                                confidence=0.7,
                                source="Wikipedia"
                            )
        except Exception as e:
            print(f"Wikipedia lookup failed: {e}")
        
        # Default: can't verify
        return Claim(
            text=clean_claim,
            claim_type="unknown",
            verified=False,
            confidence=0.0,
            source=None,
            correction=None
        )
    
    def _extract_entities(self, text: str) -> List[str]:
        """Extract potential entities from text."""
        
        # Known entities
        known_entities = [
            "einstein", "elon", "musk", "shakespeare", "gordon", "ramsay",
            "python", "java", "tony", "stark", "iron man",
            "einstein", "tesla", "spacex", "apple", "microsoft"
        ]
        
        text_lower = text.lower()
        found = [e for e in known_entities if e in text_lower]
        
        return found if found else []
    
    def verify_lyrics(self, lyrics: str) -> List[Claim]:
        """Verify all claims in lyrics."""
        
        claims = []
        
        # Split into lines
        lines = lyrics.split('\n')
        
        for line in lines:
            # Extract potential claims (sentences with numbers/dates/claims)
            if any(word in line.lower() for word in ['won', 'created', 'born', 'made', 'is', 'are']):
                claim = self.verify_claim(line)
                claims.append(claim)
        
        return claims
    
    def get_context_for_roast(self, persona_id: str, topic: str) -> List[str]:
        """Get relevant facts for a persona on a topic."""
        
        if self.index is None:
            return []
        
        # Query for context
        query = f"{persona_id} {topic}"
        query_embedding = self.embedding_model.encode([query])
        
        # Search
        distances, indices = self.index.search(query_embedding, k=5)
        
        # Get facts
        facts = []
        for idx in indices[0]:
            if idx >= 0 and idx < len(self.knowledge_texts):
                facts.append(self.knowledge_texts[idx])
        
        return facts


# Singleton instance
_fact_checker: Optional[FactChecker] = None


def get_fact_checker() -> FactChecker:
    """Get the singleton fact checker instance."""
    global _fact_checker
    if _fact_checker is None:
        _fact_checker = FactChecker()
    return _fact_checker