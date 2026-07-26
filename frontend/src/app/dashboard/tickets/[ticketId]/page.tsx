import TicketDetailPage from "@/components/TicketDetailPage";

type Props = {
  params: Promise<{
    ticketId: string;
  }>;
};

export default async function TicketConversation({
  params,
}: Props) {
  const { ticketId } = await params;

  return <TicketDetailPage ticketId={ticketId} />;
}