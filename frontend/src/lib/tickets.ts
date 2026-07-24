import { api } from "./api";
import { Ticket } from "@/types/ticket";

export async function getTickets(): Promise<Ticket[]> {
    const response = await api.get("/tickets/");
    return response.data;
}