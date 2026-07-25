export interface Order {
    id: string;
    human_readable_id: string;
    status: string;
    delivered_at:string | null
    shipment: Shipment
    has_ticket: boolean;
    ticket_status: string | null
    ticket_id: string | null
}

interface Shipment {
    driver: Driver
    status: string;
    address: string;
    amount: string;
    note: string;
}

interface Driver {

    id: string;
    created_at: string;
    updated_at: string;
    full_name: string;
    phone_number: string;
    vehicle_type: string;
    vehicle_color: string;
    plate_region: number;
    plate_prefix: number;
    plate_letter: string;
    plate_suffix: number;
}
