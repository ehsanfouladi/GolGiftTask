"use client";


import { useQuery } from "@tanstack/react-query";
import { getOrders } from "@/lib/orders";
import OrderCard from "@/components/OrderCard";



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
        <div className="space-y-4">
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