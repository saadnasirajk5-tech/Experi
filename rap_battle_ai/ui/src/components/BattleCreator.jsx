import { motion } from 'framer-motion'
import { useState } from 'react'
import { ArrowLeft, Sparkles, Zap, RefreshCw, Wand2 } from 'lucide-react'

// Battle Creator - Main interface for creating rap battles
function BattleCreator({ personas, topics, onGenerate, onDemo, isLoading, onBack }) {
  const [personaA, setPersonaA] = useState(personas[0])
  const [personaB, setPersonaB] = useState(personas[1])
  const [topic, setTopic] = useState('')
  const [beatStyle, setBeatStyle] = useState('boombap')
  
  // Beat styles
  const beatStyles = [
    { id: 'boombap', name: 'Boom Bap', bpm: 90, icon: '🎤' },
    { id: 'trap', name: 'Trap', bpm: 140, icon: '🔥' },
    { id: 'drill', name: 'Drill', bpm: 134, icon: '💀' },
    { id: 'lofi', name: 'Lo-Fi', bpm: 75, icon: '☕' },
    { id: 'gangsta', name: 'G-Funk', bpm: 95, icon: '💿' },
  ]
  
  // Handle generation
  const handleGenerate = () => {
    if (!topic.trim()) return
    onGenerate(personaA.id, personaB.id, topic)
  }
  
  // Handle demo (no API)
  const handleDemo = () => {
    if (!topic.trim()) {
      // Use random topic
      setTopic(topics[Math.floor(Math.random() * topics.length)])
    }
    onDemo(personaA.id, personaB.id, topic || topics[0])
  }
  
  // Swap personas
  const handleSwap = () => {
    const temp = personaA
    setPersonaA(personaB)
    setPersonaB(temp)
  }
  
  // Random pick
  const handleRandom = () => {
    const randomA = personas[Math.floor(Math.random() * personas.length)]
    let randomB = personas[Math.floor(Math.random() * personas.length)]
    while (randomB.id === randomA.id && personas.length > 1) {
      randomB = personas[Math.floor(Math.random() * personas.length)]
    }
    setPersonaA(randomA)
    setPersonaB(randomB)
    setTopic(topics[Math.floor(Math.random() * topics.length)])
  }
  
  return (
    <section className="min-h-screen pt-20 pb-12 px-4">
      <div className="max-w-4xl mx-auto">
        {/* Back button */}
        <motion.button
          onClick={onBack}
          className="flex items-center gap-2 text-light hover:text-white mb-8 transition-colors"
          whileHover={{ x: -5 }}
        >
          <ArrowLeft className="w-5 h-5" />
          <span>Back</span>
        </motion.button>
        
        {/* Title */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="text-center mb-12"
        >
          <h2 className="font-heading text-4xl md:text-5xl mb-4">
            <span className="gradient-text">CREATE YOUR</span>
            <br />
            <span className="text-white">BATTLE</span>
          </h2>
          <p className="text-light">Pick two personas and a topic to start the war</p>
        </motion.div>
        
        {/* Persona selection */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.1 }}
          className="grid md:grid-cols-2 gap-6 mb-8"
        >
          {/* Persona A */}
          <div className="card">
            <div className="flex items-center justify-between mb-4">
              <h3 className="font-heading text-2xl text-primary">RAPPER A</h3>
              <button
                onClick={handleSwap}
                className="p-2 rounded-lg bg-dark-700 hover:bg-dark-600 transition-colors"
                title="Swap personas"
              >
                <RefreshCw className="w-5 h-5" />
              </button>
            </div>
            
            <select
              value={personaA.id}
              onChange={(e) => setPersonaA(personas.find(p => p.id === e.target.value))}
              className="input-field"
            >
              {personas.map(p => (
                <option key={p.id} value={p.id}>
                  {p.avatar} {p.name}
                </option>
              ))}
            </select>
            
            {/* Selected persona display */}
            <div className="mt-4 p-4 rounded-xl bg-dark-700/50 flex items-center gap-4">
              <div className="w-16 h-16 rounded-full bg-gradient-to-br from-primary/20 to-secondary/20 flex items-center justify-center text-3xl">
                {personaA.avatar}
              </div>
              <div>
                <h4 className="font-semibold">{personaA.name}</h4>
                <p className="text-sm text-light">Voice: Bold & Confident</p>
              </div>
            </div>
          </div>
          
          {/* Persona B */}
          <div className="card">
            <div className="flex items-center justify-between mb-4">
              <h3 className="font-heading text-2xl text-accent">RAPPER B</h3>
            </div>
            
            <select
              value={personaB.id}
              onChange={(e) => setPersonaB(personas.find(p => p.id === e.target.value))}
              className="input-field"
            >
              {personas.map(p => (
                <option key={p.id} value={p.id}>
                  {p.avatar} {p.name}
                </option>
              ))}
            </select>
            
            {/* Selected persona display */}
            <div className="mt-4 p-4 rounded-xl bg-dark-700/50 flex items-center gap-4">
              <div className="w-16 h-16 rounded-full bg-gradient-to-br from-accent/20 to-primary/20 flex items-center justify-center text-3xl">
                {personaB.avatar}
              </div>
              <div>
                <h4 className="font-semibold">{personaB.name}</h4>
                <p className="text-sm text-light">Voice: Sharp & Witty</p>
              </div>
            </div>
          </div>
        </motion.div>
        
        {/* Topic input */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.2 }}
          className="mb-8"
        >
          <label className="block font-heading text-2xl mb-4">TOPIC</label>
          
          <input
            type="text"
            value={topic}
            onChange={(e) => setTopic(e.target.value)}
            placeholder="Enter your debate topic..."
            className="input-field text-lg"
          />
          
          {/* Suggested topics */}
          <div className="mt-4">
            <p className="text-sm text-light mb-3">Or choose a suggested topic:</p>
            <div className="flex flex-wrap gap-2">
              {topics.map((t, index) => (
                <button
                  key={index}
                  onClick={() => setTopic(t)}
                  className={`px-3 py-1 rounded-full text-sm transition-colors ${
                    topic === t 
                      ? 'bg-primary text-white' 
                      : 'bg-dark-700 text-light hover:bg-dark-600'
                  }`}
                >
                  {t}
                </button>
              ))}
            </div>
          </div>
        </motion.div>
        
        {/* Beat style selection */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.3 }}
          className="mb-8"
        >
          <label className="block font-heading text-2xl mb-4">BEAT STYLE</label>
          
          <div className="grid grid-cols-2 md:grid-cols-5 gap-3">
            {beatStyles.map(beat => (
              <button
                key={beat.id}
                onClick={() => setBeatStyle(beat.id)}
                className={`p-4 rounded-xl border transition-all ${
                  beatStyle === beat.id
                    ? 'border-primary bg-primary/10'
                    : 'border-dark-600 bg-dark-700/50 hover:border-dark-500'
                }`}
              >
                <span className="text-2xl block mb-2">{beat.icon}</span>
                <p className="font-semibold">{beat.name}</p>
                <p className="text-xs text-light">{beat.bpm} BPM</p>
              </button>
            ))}
          </div>
        </motion.div>
        
        {/* Generate buttons */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.4 }}
          className="flex flex-col sm:flex-row items-center justify-center gap-4"
        >
          {isLoading ? (
            <div className="flex items-center gap-3 px-8 py-4">
              <div className="w-6 h-6 border-2 border-primary border-t-transparent rounded-full animate-spin"></div>
              <span className="font-semibold">Generating your battle...</span>
            </div>
          ) : (
            <>
              <button
                onClick={handleGenerate}
                disabled={!topic.trim()}
                className="group relative inline-flex items-center gap-3 px-8 py-4 bg-gradient-to-r from-primary to-secondary rounded-xl font-semibold text-lg disabled:opacity-50 disabled:cursor-not-allowed overflow-hidden"
                whileHover={{ scale: 1.05 }}
                whileTap={{ scale: 0.95 }}
              >
                <div className="absolute inset-0 bg-gradient-to-r from-primary to-secondary blur-xl opacity-50 group-hover:opacity-75 transition-opacity"></div>
                <Wand2 className="relative w-5 h-5" />
                <span className="relative">Generate Battle</span>
                <Zap className="relative w-5 h-5" />
              </button>
              
              <button
                onClick={handleDemo}
                className="inline-flex items-center gap-2 px-6 py-4 border-2 border-accent text-accent rounded-xl font-semibold hover:bg-accent/10 transition-colors"
              >
                <Sparkles className="w-5 h-5" />
                Try Demo
              </button>
            </>
          )}
        </motion.div>
        
        {/* Randomize button */}
        <motion.button
          onClick={handleRandom}
          className="mt-8 mx-auto flex items-center gap-2 text-light hover:text-white transition-colors"
          whileHover={{ scale: 1.05 }}
          whileTap={{ scale: 0.95 }}
        >
          <Sparkles className="w-4 h-4" />
          <span>Randomize Everything</span>
        </motion.button>
      </div>
    </section>
  )
}

export default BattleCreator