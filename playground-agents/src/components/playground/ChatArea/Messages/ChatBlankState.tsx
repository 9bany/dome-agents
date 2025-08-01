'use client'

import { motion, Variants } from 'framer-motion'
import Icon from '@/components/ui/icon'
import React, { useState } from 'react'

const ChatBlankState = () => {
  const [hoveredIcon, setHoveredIcon] = useState<string | null>(null)

  return (
    <section
      className="flex flex-col items-center text-center font-geist"
      aria-label="Welcome message"
    >
      <div className="flex max-w-3xl flex-col gap-y-8">
        <motion.h1
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5, delay: 0.3 }}
          className="text-3xl font-[600] tracking-tight"
        >
          <div className="flex items-center justify-center gap-x-2 whitespace-nowrap font-medium">
            <Icon type="agent" size="lg" />
            <span className="flex items-center font-[600]">
              What can I help with ?
            </span>
            
          </div>
        </motion.h1>
        
      </div>
    </section>
  )
}

export default ChatBlankState
