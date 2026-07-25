export interface Ticket {
  id: string;
  human_readable_id: string;
  order: string;
  status: string;
  created_at: string;
  last_message_at: string | null;
  messages: Message[];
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