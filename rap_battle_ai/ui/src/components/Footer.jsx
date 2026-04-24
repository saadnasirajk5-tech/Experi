import { motion } from 'framer-motion'
import { Github, Twitter, Heart } from 'lucide-react'

// Simple footer
function Footer() {
  const currentYear = new Date().getFullYear()
  
  return (
    <footer className="py-8 px-4 border-t border-dark-600">
      <div className="max-w-7xl mx-auto">
        <div className="flex flex-col md:flex-row items-center justify-between gap-4">
          {/* Logo & tagline */}
          <div className="flex items-center gap-3">
            <span className="font-heading text-xl gradient-text">RAP BATTLE AI</span>
            <span className="text-dark-500">|</span>
            <span className="text-light text-sm">AI-Powered Rap Battles</span>
          </div>
          
          {/* Links */}
          <div className="flex items-center gap-6">
            <a href="#" className="text-light hover:text-white transition-colors text-sm">
              Privacy
            </a>
            <a href="#" className="text-light hover:text-white transition-colors text-sm">
              Terms
            </a>
            <a href="#" className="text-light hover:text-white transition-colors text-sm">
              Contact
            </a>
          </div>
          
          {/* Social & credits */}
          <div className="flex items-center gap-4">
            <motion.a
              href="https://github.com"
              target="_blank"
              rel="noopener noreferrer"
              className="p-2 rounded-lg hover:bg-dark-700 transition-colors"
              whileHover={{ scale: 1.1 }}
              whileTap={{ scale: 0.95 }}
            >
              <Github className="w-5 h-5" />
            </motion.a>
            
            <motion.a
              href="https://twitter.com"
              target="_blank"
              rel="noopener noreferrer"
              className="p-2 rounded-lg hover:bg-dark-700 transition-colors"
              whileHover={{ scale: 1.1 }}
              whileTap={{ scale: 0.95 }}
            >
              <Twitter className="w-5 h-5" />
            </motion.a>
          </div>
        </div>
        
        {/* Copyright */}
        <div className="mt-6 pt-6 border-t border-dark-700 text-center">
          <p className="text-light text-sm flex items-center justify-center gap-2">
            Made with <Heart className="w-4 h-4 text-primary" /> by 
            <span className="gradient-text">RAP BATTLE AI</span>
            © {currentYear}
          </p>
        </div>
      </div>
    </footer>
  )
}

export default Footer