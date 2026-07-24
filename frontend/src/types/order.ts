export interface Order {
    id: string;
    human_readable_id: string;
    status: string;
    delivered_at:string | null
}