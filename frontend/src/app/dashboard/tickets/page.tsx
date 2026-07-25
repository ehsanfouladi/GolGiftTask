import TicketList from '@/components/TicketList'
import { getTickets } from '@/lib/tickets'
import { useQuery } from '@tanstack/react-query'
import React from 'react'

const MyTickets = () => {
    
  return (
    <TicketList />
  )
}

export default MyTickets