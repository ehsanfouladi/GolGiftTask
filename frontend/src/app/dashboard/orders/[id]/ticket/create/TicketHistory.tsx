"use client";

import { getTicket } from "@/lib/tickets";
import { useQuery } from "@tanstack/react-query";

import Image from "next/image";

import {
  Card,
  CardContent,
  CardHeader,
  CardTitle,
  CardDescription,
} from "@/components/ui/card";

import { Badge } from "@/components/ui/badge";
import { Skeleton } from "@/components/ui/skeleton";

import {
  User,
  ShieldCheck,
  Paperclip,
} from "lucide-react";

type TicketHistoryProps = {
  ticketId: string;
};

const statusColor: Record<string, string> = {
  open: "bg-emerald-500",
  closed: "bg-zinc-500",
  pending: "bg-amber-500",
};

const formatDate = (date: string) =>
  new Date(date).toLocaleString();

const TicketHistory = ({ ticketId }: TicketHistoryProps) => {
  const {
    data: ticket,
    isLoading,
    error,
  } = useQuery({
    queryKey: ["ticket", ticketId],
    queryFn: () => getTicket(ticketId),
  });

  if (isLoading) {
    return (
      <Card className="rounded-2xl">
        <CardContent className="space-y-4 p-6">
          <Skeleton className="h-5 w-40" />
          <Skeleton className="h-28 w-full" />
          <Skeleton className="h-28 w-full" />
        </CardContent>
      </Card>
    );
  }

  if (error || !ticket) {
    return (
      <Card className="rounded-2xl">
        <CardContent className="p-8 text-center text-muted-foreground">
          Unable to load ticket history.
        </CardContent>
      </Card>
    );
  }

  return (
    <div className="mx-auto w-full shadow-sm border-t-0">
      <div className=" bg-gradient-to-r from-primary/5 to-transparent px-4 pt-0">
        <div className="flex items-center justify-between">
          <div>
            <CardTitle>{ticket.human_readable_id}</CardTitle>

            <CardDescription>
              Conversation history
            </CardDescription>
          </div>

          <Badge
            className={`capitalize text-white ${
              statusColor[ticket.status] ??
              "bg-primary"
            }`}
          >
            {ticket.status}
          </Badge>
        </div>
      </div>

      <CardContent className="space-y-5 p-6">
        {ticket.messages.length === 0 && (
          <p className="text-center text-sm text-muted-foreground">
            No messages yet.
          </p>
        )}

        {ticket.messages.map((message) => {
          const isCustomer =
            message.sender_type === "customer";

          return (
            <div
              key={message.id}
              className={`flex ${
                isCustomer
                  ? "justify-start"
                  : "justify-end"
              }`}
            >
              <div
                className={`max-w-[80%] rounded-2xl border p-4 ${
                  isCustomer
                    ? "bg-gray-200"
                    : "bg-gray-800 text-primary-foreground"
                }`}
              >
                <div className="mb-3 flex items-center gap-2">
                  <div
                    className={`flex h-8 w-8 items-center justify-center rounded-full ${
                      isCustomer
                        ? "bg-sky-100 text-sky-600"
                        : "bg-white/20"
                    }`}
                  >
                    {isCustomer ? (
                      <User className="h-4 w-4" />
                    ) : (
                      <ShieldCheck className="h-4 w-4" />
                    )}
                  </div>

                  <div>
                    <p className="text-sm font-semibold">
                      {isCustomer
                        ? message.author_name
                        : "Support"}
                    </p>

                    <p
                      className={`text-xs ${
                        isCustomer
                          ? "text-muted-foreground"
                          : "text-primary-foreground/70"
                      }`}
                    >
                      {formatDate(message.created_at)}
                    </p>
                  </div>
                </div>

                <p className="whitespace-pre-wrap text-sm leading-6">
                  {message.body}
                </p>

                {message.attachments?.length > 0 && (
                  <div className="mt-4">
                    <div className="mb-3 flex items-center gap-2 text-sm">
                      <Paperclip className="h-4 w-4" />
                      Attachments
                    </div>

                    <div className="grid grid-cols-2 gap-3 md:grid-cols-3">
                      {message.attachments.map(
                        (attachment) => (
                          <a
                            key={attachment.id}
                            href={attachment.file}
                            target="_blank"
                            rel="noopener noreferrer"
                          >
                            <Image
                              src={attachment.file}
                              alt="Attachment"
                              width={200}
                              height={150}
                              className="rounded-xl border object-cover transition hover:opacity-90"
                              unoptimized
                            />
                          </a>
                        )
                      )}
                    </div>
                  </div>
                )}
              </div>
            </div>
          );
        })}
      </CardContent>
    </div>
  );
};

export default TicketHistory;