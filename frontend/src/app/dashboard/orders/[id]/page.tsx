import OrderDetailCard from '@/components/OrderDetailCard';
import { getOrder } from '@/lib/orders';
import { useQuery } from '@tanstack/react-query';
import React from 'react'

const OrderDetailPage = async ({params,}: {params: Promise<{id: string}>}) => {
  
    const { id } = await params;
    return (
    <div className='flex justify-center p-8'>
        <OrderDetailCard id={id} />
    </div>
  )
}

export default OrderDetailPage