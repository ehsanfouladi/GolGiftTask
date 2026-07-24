import { api } from "./api";
import { Order } from "@/types/order";

export async function getOrders(): Promise<Order[]> {
    const response = await api.get("/orders/");
    return response.data.results;
}