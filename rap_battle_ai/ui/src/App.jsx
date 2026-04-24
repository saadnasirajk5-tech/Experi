import { useState, useEffect } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import Header from './components/Header'
import Hero from './components/Hero'
import BattleCreator from './components/BattleCreator'
import BattlePlayer from './components/BattlePlayer'
import Footer from './components/Footer'

// Available personas for selection
const PERSONAS = [
  { id: 'einstein', name: 'Albert Einstein', avatar: '🧠' },
  { id: 'elon', name: 'Elon Musk', avatar: '🚀' },
  { id: 'shakespeare', name: 'William Shakespeare', avatar: '🎭' },
  { id: 'mom', name: 'Your Mom', avatar: '👩' },
  { id: 'code', name: 'Your Code', avatar: '🐛' },
  { id: 'capitalism', name: 'Capitalism', avatar: '💰' },
  { id: 'socialism', name: 'Socialism', avatar: '✊' },
  { id: 'python', name: 'Python', avatar: '🐍' },
  { id: 'java', name: 'Java', avatar: '☕' },
  { id: 'gordon', name: 'Gordon Ramsay', avatar: '👨‍🍳' },
  { id: 'tony', name: 'Tony Stark', avatar: '🤖' },
]

// Suggested topics
const SUGGESTED_TOPICS = [
  'Which programming language is best?',
  'Is AI going to take over the world?',
  'Capitalism vs Socialism',
  'Elon vs NASA - who wins space?',
  'Python vs Java: The eternal war',
  'Coffee vs Tea',
  'Vim vs Emacs',
  'Cats vs Dogs',
]

function App() {
  const [view, setView] = useState('home') // home, create, battle
  const [battleData, setBattleData] = useState(null)
  const [isLoading, setIsLoading] = useState(false)
  
  // Handle battle generation
  const handleGenerateBattle = async (personaA, personaB, topic) => {
    setIsLoading(true)
    try {
      const response = await fetch('/api/generate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          persona_a: personaA,
          persona_b: personaB,
          topic: topic
        })
      })
      
      const data = await response.json()
      setBattleData(data)
      setView('battle')
    } catch (error) {
      console.error('Battle generation failed:', error)
    } finally {
      setIsLoading(false)
    }
  }
  
  // Demo mode (when API is not available)
  const handleDemoBattle = async (personaA, personaB, topic) => {
    setIsLoading(true)
    
    // Simulate generation delay
    await new Promise(resolve => setTimeout(resolve, 2000))
    
    // Generate demo data
    const demoBattle = {
      lyrics_a: `Yo, I'm the master of this game, no debate\nI drop knowledge like it's obsolescent code\nYour arguments weak, full of bugs and errors\nI'm Einstein fused with Tony Stark, these are my superpowers\nYeah!`,
      lyrics_b: `Let me educate you on how the game is played\nMy vision's infinite, your vision's about to fade\nI code with precision like a Tesla in space\nCan't touch this royal tech, accept your face\nBoom!`,
      audio_url: null,
      video_url: null,
      duration: 30
    }
    
    setBattleData(demoBattle)
    setView('battle')
    setIsLoading(false)
  }
  
  return (
    <div className="min-h-screen flex flex-col">
      {/* Header */}
      <Header />
      
      {/* Main content */}
      <main className="flex-1">
        <AnimatePresence mode="wait">
          {view === 'home' && (
            <motion.div
              key="home"
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
            >
              <Hero 
                onStartBattle={() => setView('create')} 
                personas={PERSONAS}
              />
            </motion.div>
          )}
          
          {view === 'create' && (
            <motion.div
              key="create"
              initial={{ opacity: 0, x: 50 }}
              animate={{ opacity: 1, x: 0 }}
              exit={{ opacity: 0, x: -50 }}
            >
              <BattleCreator 
                personas={PERSONAS}
                topics={SUGGESTED_TOPICS}
                onGenerate={handleGenerateBattle}
                onDemo={handleDemoBattle}
                isLoading={isLoading}
                onBack={() => setView('home')}
              />
            </motion.div>
          )}
          
          {view === 'battle' && battleData && (
            <motion.div
              key="battle"
              initial={{ opacity: 0, scale: 0.95 }}
              animate={{ opacity: 1, scale: 1 }}
              exit={{ opacity: 0, scale: 0.95 }}
            >
              <BattlePlayer 
                battleData={battleData}
                onNewBattle={() => setView('create')}
                onHome={() => setView('home')}
              />
            </motion.div>
          )}
        </AnimatePresence>
      </main>
      
      {/* Footer */}
      <Footer />
    </div>
  )
}

export default App