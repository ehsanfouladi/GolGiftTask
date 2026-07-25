"use client";


import { useQuery } from "@tanstack/react-query";
import { getOrders } from "@/lib/orders";
import OrderCard from "@/components/OrderCard";
import Link from "next/link";



const OrderList = () => {
    const{
        data: orders,
        isLoading,
        error,
    } = useQuery({
        queryKey: ["orders"],
        queryFn: getOrders,
    });
    if (isLoading) {
        return <p>Loading ...</p>;
    }
    return (
        <div className="flex flex-wrap gap-6 max-w-full" >
            {orders?.map(order => (
                <OrderCard
                    key={order.id}
                    order={order}
                />
            ))}
        </div>
    )
}

export default OrderList