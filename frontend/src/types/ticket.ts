export interface Ticket {
  id: string;
  human_readable_id: string;
  customer_name: string;
  order: string;
  order_human: string;
  status: string;
  last_message_at: string | null;
  created_at: string;
  messages: Message[];
  can_be_reopened: boolean;
  unanswered_message_count: number 
  last_customer_activity: string
}

export interface Message {
  id: string;
  author_name: string;
  sender_type: "customer" | "support";
  body: string;
  created_at: string;
  attachments: Attachment[];
}

interface Attachment {
    id: string;
    file: string;
    original_filename: string;
}
