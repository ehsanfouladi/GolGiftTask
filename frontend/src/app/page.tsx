"use client";


import { useQuery } from "@tanstack/react-query";
import OrderPage from "./dashboard/orders/page";

import React from 'react'
import { me } from "@/lib/auth";
import TicketList from "@/components/TicketList";

const Home = () => {
  const {
    data: user,
    isLoading,
    error
  } = useQuery({
    queryKey: ["user"],
    queryFn: me,
  })

  if (isLoading) {
    return <div>loading...</div>
  }
  
  return (

    <div>
      {user?.is_staff ? <TicketList /> :  <OrderPage />}
    </div>
  )
}

export default Home