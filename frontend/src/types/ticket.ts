export interface Ticket {
    id: string;
    human_readable_id: string;
    order: string;
    status: string;
    created_at: string;
    last_message_at: string | null;
}