import { Order } from "@/types/order";

interface Props {
    order: Order;
}

const OrderCard = ({order,}:Props)=>{
    return (
        <div className="rounded border p-4">
            <h2 className="font-semibold">
                {order.human_readable_id}
            </h2>

            <p>{order.status}</p>
        </div>
    )
}

export default OrderCard;