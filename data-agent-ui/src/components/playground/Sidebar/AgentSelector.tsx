'use client'

import * as React from 'react'
import { usePlaygroundStore } from '@/store'
import { useQueryState } from 'nuqs'
import Icon from '@/components/ui/icon'
import { useEffect } from 'react'
import useChatActions from '@/hooks/useChatActions'

export function AgentSelector() {
  const { agents, setMessages, setSelectedModel, setHasStorage } =
    usePlaygroundStore()
  const { focusChatInput } = useChatActions()
  const [agentId, setAgentId] = useQueryState('agent', {
    parse: (value) => value || undefined,
    history: 'push'
  })
  const [, setSessionId] = useQueryState('session')

  // Set the model when the component mounts if an agent is already selected
  useEffect(() => {
    if (agentId && agents.length > 0) {
      const agent = agents.find((agent) => agent.value === agentId)
      if (agent) {
        setSelectedModel(agent.model.provider || '')
        setHasStorage(!!agent.storage)
        if (agent.model.provider) {
          focusChatInput()
        }
      } else {
        setAgentId(agents[0].value)
      }
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [agentId, agents, setSelectedModel])

  return (
    <>
      {
        agents.at(0)?.memory && <div className="flex items-center gap-2">
          <div className="text-xs font-medium uppercase text-primary">
            Memory:
          </div>
        </div>
      }
      
      {
        agents?.[0]?.tools && (
          <>
          <div className="flex items-center gap-2">
            <Icon type="hammer" size="xs" />
            <span className="text-xs font-medium uppercase text-white">Tools</span>
          </div>
          <ul className="list-disc items-center gap-2">
            
            {agents[0].tools.map((tool, idx) => (
              <li
                key={idx}
                className="text-xs font-medium uppercase text-primary block"
              >
                - {tool}
              </li>
            ))}
          </ul>
          </>
        )
      }
      
    </>
  )
}
