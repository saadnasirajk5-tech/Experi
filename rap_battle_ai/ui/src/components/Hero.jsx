import { motion } from 'framer-motion'
import { useState, useEffect } from 'react'
import { Play, Sparkles, Zap } from 'lucide-react'

// Animated floating particles
function FloatingParticles() {
  const [particles, setParticles] = useState([])
  
  useEffect(() => {
    const colors = ['#FF0080', '#7928CA', '#00FF88', '#7928CA']
    const newParticles = Array.from({ length: 20 }, (_, i) => ({
      id: i,
      x: Math.random() * 100,
      delay: Math.random() * 5,
      duration: 3 + Math.random() * 4,
      color: colors[Math.floor(Math.random() * colors.length)],
      size: 2 + Math.random() * 4
    }))
    setParticles(newParticles)
  }, [])
  
  return (
    <div className="absolute inset-0 overflow-hidden pointer-events-none">
      {particles.map(particle => (
        <motion.div
          key={particle.id}
          className="absolute rounded-full"
          style={{
            left: `${particle.x}%`,
            width: particle.size,
            height: particle.size,
            background: particle.color,
            boxShadow: `0 0 ${particle.size * 2}px ${particle.color}`
          }}
          animate={{
            y: [-50, -1000],
            opacity: [0, 1, 1, 0],
          }}
          transition={{
            duration: particle.duration,
            delay: particle.delay,
            repeat: Infinity,
            ease: 'linear'
          }}
        />
      ))}
    </div>
  )
}

// Animated waveform bars
function WaveformBars() {
  return (
    <div className="flex items-end gap-1 h-16">
      {[...Array(16)].map((_, i) => (
        <motion.div
          key={i}
          className="w-2 bg-gradient-to-t from-primary to-secondary rounded-full"
          animate={{
            height: [20, 60, 30, 80, 40, 60],
          }}
          transition={{
            duration: 0.8,
            repeat: Infinity,
            delay: i * 0.05,
            ease: 'easeInOut'
          }}
        />
      ))}
    </div>
  )
}

// Hero section with CTAs
function Hero({ onStartBattle, personas }) {
  // Get two random personas for display
  const displayPersonas = personas.slice(0, 2)
  
  return (
    <section className="relative min-h-screen flex items-center justify-center overflow-hidden pt-16">
      {/* Background effects */}
      <div className="absolute inset-0 bg-gradient-to-b from-dark-900 via-dark-800 to-dark-900"></div>
      <FloatingParticles />
      
      {/* Grid pattern overlay */}
      <div 
        className="absolute inset-0 opacity-5"
        style={{
          backgroundImage: `linear-gradient(rgba(255,255,255,0.1) 1px, transparent 1px),
                          linear-gradient(90deg, rgba(255,255,255,0.1) 1px, transparent 1px)`,
          backgroundSize: '50px 50px'
        }}
      ></div>
      
      {/* Main content */}
      <div className="relative z-10 max-w-5xl mx-auto px-4 text-center">
        {/* Badge */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-primary/10 border border-primary/30 mb-8"
        >
          <Sparkles className="w-4 h-4 text-primary" />
          <span className="text-sm text-primary font-medium">AI-Powered Rap Battles</span>
        </motion.div>
        
        {/* Main title */}
        <motion.h1
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.1 }}
          className="font-heading text-6xl md:text-8xl lg:text-9xl tracking-wider mb-6"
        >
          <span className="gradient-text">DROP THE</span>
          <br />
          <span className="text-white neon-text">HEAT 🔥</span>
        </motion.h1>
        
        {/* Subtitle */}
        <motion.p
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.2 }}
          className="text-xl md:text-2xl text-light max-w-2xl mx-auto mb-12"
        >
          Two AI voices. Real facts. Unlimited disses. 
          Generate viral rap battles in seconds.
        </motion.p>
        
        {/* Persona avatars */}
        <motion.div
          initial={{ opacity: 0, scale: 0.9 }}
          animate={{ opacity: 1, scale: 1 }}
          transition={{ delay: 0.3 }}
          className="flex items-center justify-center gap-8 mb-12"
        >
          {/* VS badge */}
          <div className="relative">
            <div className="absolute inset-0 bg-primary blur-xl opacity-40 animate-pulse"></div>
            <span className="relative font-heading text-4xl text-primary">VS</span>
          </div>
          
          {displayPersonas.map((persona, index) => (
            <motion.div
              key={persona.id}
              initial={{ opacity: 0, x: index === 0 ? -50 : 50 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: 0.4 + index * 0.1 }}
              className="relative"
            >
              {/* Avatar circle */}
              <motion.div
                className="w-24 h-24 md:w-32 md:h-32 rounded-full bg-dark-700 border-4 border-dark-600 flex items-center justify-center text-4xl md:text-5xl"
                animate={{ 
                  y: [0, -10, 0],
                }}
                transition={{
                  duration: 2,
                  repeat: Infinity,
                  delay: index * 0.3
                }}
              >
                {persona.avatar}
              </motion.div>
              
              {/* Glow effect */}
              <motion.div
                className="absolute inset-0 rounded-full bg-gradient-to-br from-primary/20 to-secondary/20 blur-xl"
                animate={{
                  scale: [1, 1.2, 1],
                }}
                transition={{
                  duration: 2,
                  repeat: Infinity,
                }}
              ></motion.div>
              
              {/* Name */}
              <p className="absolute -bottom-8 left-1/2 -translate-x-1/2 whitespace-nowrap font-heading text-lg text-light">
                {persona.name}
              </p>
            </motion.div>
          ))}
          
          {/* VS badge mirrored */}
          <div className="relative">
            <div className="absolute inset-0 bg-accent blur-xl opacity-40 animate-pulse"></div>
            <span className="relative font-heading text-4xl text-accent">VS</span>
          </div>
        </motion.div>
        
        {/* Waveform animation */}
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.5 }}
          className="flex justify-center mb-12"
        >
          <WaveformBars />
        </motion.div>
        
        {/* CTA Buttons */}
        <motion.div
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.6 }}
          className="flex flex-col sm:flex-row items-center justify-center gap-4"
        >
          <motion.button
            onClick={onStartBattle}
            className="group relative inline-flex items-center gap-3 px-8 py-4 bg-gradient-to-r from-primary to-secondary rounded-xl font-semibold text-lg overflow-hidden"
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
          >
            {/* Button glow effect */}
            <div className="absolute inset-0 bg-gradient-to-r from-primary to-secondary blur-xl opacity-50 group-hover:opacity-75 transition-opacity"></div>
            
            <Play className="w-5 h-5" />
            <span className="relative">Start Battle</span>
            
            <Zap className="w-5 h-5 opacity-50" />
          </motion.button>
          
          <motion.a
            href="#gallery"
            className="inline-flex items-center gap-2 px-8 py-4 border-2 border-dark-600 rounded-xl font-semibold text-lg hover:border-primary/50 transition-colors"
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
          >
            View Gallery
          </motion.a>
        </motion.div>
        
        {/* Features grid */}
        <motion.div
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.7 }}
          className="grid grid-cols-1 md:grid-cols-3 gap-6 mt-20"
        >
          {[
            { icon: '🎤', title: 'Two Voices', desc: 'Distinct AI voices for each rapper' },
            { icon: '🧠', title: 'Fact-Checked', desc: 'Real facts, no hallucinated roasts' },
            { icon: '🎬', title: 'Video Export', desc: '60-sec videos for TikTok & Reels' }
          ].map((feature, index) => (
            <motion.div
              key={feature.title}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.8 + index * 0.1 }}
              className="p-6 rounded-2xl bg-dark-800/50 border border-dark-600 hover:border-primary/30 transition-colors"
            >
              <span className="text-4xl mb-4 block">{feature.icon}</span>
              <h3 className="font-heading text-xl mb-2">{feature.title}</h3>
              <p className="text-light">{feature.desc}</p>
            </motion.div>
          ))}
        </motion.div>
      </div>
      
      {/* Bottom gradient */}
      <div className="absolute bottom-0 left-0 right-0 h-32 bg-gradient-to-t from-dark-900 to-transparent"></div>
    </section>
  )
}

export default Hero