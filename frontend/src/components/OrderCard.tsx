import { Order } from "@/types/order";
import Link from "next/link";


interface Props {
    order: Order;
}

const OrderCard = ({order,}:Props)=>{
    return (
        <div className="rounded border p-4">
            <h2 className="font-semibold">
                {order.human_readable_id}
            </h2>

            <p>Status: {order.status}</p>
            <Link
                href={`/dashboard/orders/${order.id}/ticket/create`}
                className="mt-3 inline-block rounded bg-blue-600 px-4 py-2 text-white"
            >
                Open Ticket 
            </Link>
        </div>
    )
}

export default OrderCard;