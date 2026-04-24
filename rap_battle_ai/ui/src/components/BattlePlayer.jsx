import { motion } from 'framer-motion'
import { useState, useRef, useEffect } from 'react'
import { Play, Pause, Download, Share2, Home, Plus, Volume2, Maximize } from 'lucide-react'

// Lyrics display with karaoke effect
function LyricsDisplay({ lyrics, color, isPlaying }) {
  const lines = lyrics.split('\n')
  
  return (
    <div className="space-y-3">
      {lines.map((line, index) => (
        <motion.div
          key={index}
          className={`text-lg md:text-xl font-rap leading-relaxed ${
            isPlaying ? 'text-white' : 'text-light/70'
          }`}
          animate={isPlaying ? {
            textShadow: [
              `0 0 10px ${color}`,
              `0 0 20px ${color}`,
              `0 0 10px ${color}`,
            ]
          } : {}}
          transition={{
            duration: 0.5,
            delay: index * 0.3
          }}
        >
          <span 
            className="inline-block"
            style={{ color: isPlaying ? color : undefined }}
          >
            {line || '\u00A0'}
          </span>
        </motion.div>
      ))}
    </div>
  )
}

// Animated waveform bars for audio visualization
function AudioWaveform({ isPlaying }) {
  return (
    <div className="flex items-end gap-1 h-12">
      {[...Array(24)].map((_, i) => (
        <motion.div
          key={i}
          className="w-1 bg-gradient-to-t from-primary to-accent rounded-full"
          animate={isPlaying ? {
            height: [20, 60, 30, 80, 40, 50],
          } : { height: 20 }}
          transition={{
            duration: 0.6,
            repeat: Infinity,
            delay: i * 0.025,
            ease: 'easeInOut'
          }}
        />
      ))}
    </div>
  )
}

// Battle Player - Display generated rap battle
function BattlePlayer({ battleData, onNewBattle, onHome }) {
  const [isPlaying, setIsPlaying] = useState(false)
  const [currentLine, setCurrentLine] = useState(0)
  const [volume, setVolume] = useState(80)
  const [showLyrics, setShowLyrics] = useState('a') // 'a' or 'b'
  const audioRef = useRef(null)
  
  // Handle play/pause
  const togglePlay = () => {
    setIsPlaying(!isPlaying)
    if (isPlaying) {
      // Pause animation
    } else {
      // Start animation
    }
  }
  
  // Lyrics for each rapper
  const lyricsA = battleData?.lyrics_a || "Loading..."
  const lyricsB = battleData?.lyrics_b || "Loading..."
  
  // Current lyrics based on who's "singing"
  const currentLyrics = showLyrics === 'a' ? lyricsA : lyricsB
  const opponentLyrics = showLyrics === 'a' ? lyricsB : lyricsA
  const currentColor = showLyrics === 'a' ? '#FF0080' : '#00FF88'
  
  return (
    <section className="min-h-screen pt-20 pb-12 px-4">
      <div className="max-w-5xl mx-auto">
        {/* Header with controls */}
        <motion.div
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: 1, y: 0 }}
          className="flex items-center justify-between mb-8"
        >
          <button
            onClick={onHome}
            className="flex items-center gap-2 text-light hover:text-white transition-colors"
          >
            <Home className="w-5 h-5" />
            <span>Home</span>
          </button>
          
          <h2 className="font-heading text-2xl md:text-3xl">
            <span className="gradient-text">RAP BATTLE</span>
          </h2>
          
          <button
            onClick={onNewBattle}
            className="flex items-center gap-2 text-primary hover:text-white transition-colors"
          >
            <Plus className="w-5 h-5" />
            <span>New</span>
          </button>
        </motion.div>
        
        {/* Main player area */}
        <div className="grid md:grid-cols-2 gap-8">
          {/* Rapper A panel */}
          <motion.div
            initial={{ opacity: 0, x: -50 }}
            animate={{ opacity: 1, x: 0 }}
            className={`p-6 rounded-2xl border-2 transition-all ${
              showLyrics === 'a' 
                ? 'border-primary bg-primary/10 shadow-[0_0_30px_rgba(255,0,128,0.2)]' 
                : 'border-dark-600 bg-dark-800/30'
            }`}
          >
            <div className="flex items-center gap-4 mb-6">
              <div className="w-16 h-16 rounded-full bg-gradient-to-br from-primary to-secondary flex items-center justify-center text-3xl">
                🧠
              </div>
              <div>
                <h3 className="font-heading text-2xl text-primary">RAPPER A</h3>
                <p className="text-light">Albert Einstein</p>
              </div>
            </div>
            
            <LyricsDisplay
              lyrics={lyricsA}
              color="#FF0080"
              isPlaying={showLyrics === 'a' && isPlaying}
            />
          </motion.div>
          
          {/* Rapper B panel */}
          <motion.div
            initial={{ opacity: 0, x: 50 }}
            animate={{ opacity: 1, x: 0 }}
            className={`p-6 rounded-2xl border-2 transition-all ${
              showLyrics === 'b' 
                ? 'border-accent bg-accent/10 shadow-[0_0_30px_rgba(0,255,136,0.2)]' 
                : 'border-dark-600 bg-dark-800/30'
            }`}
          >
            <div className="flex items-center gap-4 mb-6">
              <div className="w-16 h-16 rounded-full bg-gradient-to-br from-accent to-primary flex items-center justify-center text-3xl">
                🚀
              </div>
              <div>
                <h3 className="font-heading text-2xl text-accent">RAPPER B</h3>
                <p className="text-light">Elon Musk</p>
              </div>
            </div>
            
            <LyricsDisplay
              lyrics={lyricsB}
              color="#00FF88"
              isPlaying={showLyrics === 'b' && isPlaying}
            />
          </motion.div>
        </div>
        
        {/* Player controls */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.3 }}
          className="fixed bottom-0 left-0 right-0 p-4 bg-dark-900/95 backdrop-blur-lg border-t border-dark-600"
        >
          <div className="max-w-5xl mx-auto">
            <div className="flex items-center gap-6">
              {/* Play/Pause */}
              <motion.button
                onClick={togglePlay}
                className="w-14 h-14 rounded-full bg-gradient-to-r from-primary to-secondary flex items-center justify-center"
                whileHover={{ scale: 1.1 }}
                whileTap={{ scale: 0.95 }}
              >
                {isPlaying ? (
                  <Pause className="w-6 h-6" />
                ) : (
                  <Play className="w-6 h-6 ml-1" />
                )}
              </motion.button>
              
              {/* Waveform visualization */}
              <div className="flex-1">
                <AudioWaveform isPlaying={isPlaying} />
              </div>
              
              {/* Progress */}
              <div className="hidden md:flex items-center gap-4 text-sm text-light">
                <span>0:00</span>
                <div className="w-32 h-1 bg-dark-700 rounded-full overflow-hidden">
                  <motion.div
                    className="h-full bg-primary"
                    initial={{ width: 0 }}
                    animate={{ width: '30%' }}
                    transition={{ duration: 1 }}
                  />
                </div>
                <span>0:{battleData?.duration || '30'}</span>
              </div>
              
              {/* Volume */}
              <div className="hidden md:flex items-center gap-2">
                <Volume2 className="w-5 h-5 text-light" />
                <input
                  type="range"
                  min="0"
                  max="100"
                  value={volume}
                  onChange={(e) => setVolume(parseInt(e.target.value))}
                  className="w-20 accent-primary"
                />
              </div>
              
              {/* Download/Share */}
              <div className="flex items-center gap-2">
                <motion.button
                  className="p-3 rounded-lg border border-dark-600 hover:border-primary transition-colors"
                  whileHover={{ scale: 1.1 }}
                  whileTap={{ scale: 0.95 }}
                  title="Download video"
                >
                  <Download className="w-5 h-5" />
                </motion.button>
                
                <motion.button
                  className="p-3 rounded-lg border border-dark-600 hover:border-primary transition-colors"
                  whileHover={{ scale: 1.1 }}
                  whileTap={{ scale: 0.95 }}
                  title="Share"
                >
                  <Share2 className="w-5 h-5" />
                </motion.button>
                
                <motion.button
                  className="p-3 rounded-lg border border-dark-600 hover:border-primary transition-colors"
                  whileHover={{ scale: 1.1 }}
                  whileTap={{ scale: 0.95 }}
                  title="Fullscreen"
                >
                  <Maximize className="w-5 h-5" />
                </motion.button>
              </div>
            </div>
          </div>
        </motion.div>
        
        {/* Side actions */}
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.5 }}
          className="mt-12 flex justify-center gap-4"
        >
          <button
            onClick={onNewBattle}
            className="btn-primary flex items-center gap-2"
          >
            <Plus className="w-5 h-5" />
            New Battle
          </button>
          
          <button
            onClick={onHome}
            className="btn-secondary flex items-center gap-2"
          >
            <Home className="w-5 h-5" />
            Back to Home
          </button>
        </motion.div>
        
        {/* Battle info */}
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.6 }}
          className="mt-8 text-center"
        >
          <div className="inline-flex items-center gap-4 px-6 py-3 rounded-full bg-dark-800 border border-dark-600">
            <span className="text-sm text-light">Duration:</span>
            <span className="font-mono text-primary">{battleData?.duration || 30}s</span>
            <span className="text-dark-500">|</span>
            <span className="text-sm text-light">Style:</span>
            <span className="font-mono text-accent">Boom Bap</span>
          </div>
        </motion.div>
      </div>
    </section>
  )
}

export default BattlePlayer