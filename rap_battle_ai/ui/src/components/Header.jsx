import { motion } from 'framer-motion'
import { Mic2, Music, Zap } from 'lucide-react'

// Header component with navigation
function Header() {
  return (
    <header className="fixed top-0 left-0 right-0 z-50 glass border-b border-dark-600">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-16">
          {/* Logo */}
          <motion.div 
            className="flex items-center gap-3"
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
          >
            <div className="relative">
              {/* Glow effect behind logo */}
              <div className="absolute inset-0 bg-primary blur-xl opacity-50 animate-pulse-slow"></div>
              <Mic2 className="relative w-8 h-8 text-primary" />
            </div>
            <span className="font-heading text-2xl tracking-wider">
              <span className="gradient-text">RAP BATTLE</span>
              <span className="text-primary"> AI</span>
            </span>
          </motion.div>
          
          {/* Navigation */}
          <nav className="hidden md:flex items-center gap-8">
            {['Home', 'Create', 'Gallery', 'About'].map((item, index) => (
              <motion.a
                key={item}
                href={item === 'Home' ? '#' : `#${item.toLowerCase()}`}
                className="text-light hover:text-white transition-colors font-medium"
                initial={{ opacity: 0, y: -10 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.1 * index }}
              >
                {item}
              </motion.a>
            ))}
          </nav>
          
          {/* Gradient border effect */}
          <div className="absolute bottom-0 left-0 right-0 h-px bg-gradient-to-r from-transparent via-primary to-transparent"></div>
        </div>
      </div>
    </header>
  )
}

export default Header