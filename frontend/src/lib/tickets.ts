import { api } from "./api";
import { Ticket } from "@/types/ticket";


interface CreateTicketPayload {
    order: string;
    body: string;
    attachments?: File[];
}


interface CreateTicketMessagePayload {
    ticketId: string;
    body: string;
    attachments?: File[];
}


export async function getTickets(): Promise<Ticket[]> {
    const response = await api.get("/tickets/");
    return response.data.results;
}

export async function getTicket(id: string): Promise<Ticket> {
    const response = await api.get(`/tickets/${id}/`);
    return response.data;
}

export async function createTicketMessage({
  ticketId,
  body,
  attachments,
}: CreateTicketMessagePayload) {
  const formData = new FormData();

  formData.append("body", body);

  attachments?.forEach((file) => {
    formData.append("attachments", file);
  });

  const response = await api.post(
    `/tickets/${ticketId}/messages/`,
    formData,
    {
      headers: {
        "Content-Type": "multipart/form-data",
      },
    }
  );

  return response.data;
}


export async function createTicket(
    payload: CreateTicketPayload
) {
    const formData = new FormData();

    formData.append(
        "order",
        payload.order
    );

    formData.append(
        "body",
        payload.body
    );

    payload.attachments?.forEach(file => {
        formData.append(
            "attachments",
            file
        );
    });

    const response = await api.post(
        "/tickets/",
        formData,
        {
            headers: {
                "Content-Type": "multipart/form-data"
            },
        }
    );
    return response.data
}

export async function closeTicket(ticketId: string) {
	const response = await api.post(
		`/tickets/${ticketId}/close/`
	);

	return response.data;
}