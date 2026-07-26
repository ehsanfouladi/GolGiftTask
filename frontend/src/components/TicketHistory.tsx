"use client";

import Image from "next/image";

import {
  CardContent,
  CardDescription,
  CardTitle,
} from "@/components/ui/card";

import { Badge } from "@/components/ui/badge";

import {
  User,
  ShieldCheck,
  Paperclip,
} from "lucide-react";

import { Ticket } from "@/types/ticket";

type TicketHistoryProps = {
  ticket: Ticket;
};

const statusColor: Record<string, string> = {
  open: "bg-emerald-500",
  closed: "bg-zinc-500",
  pending: "bg-amber-500",
};

const formatDate = (date: string) =>
  new Date(date).toLocaleString();

export default function TicketHistory({
  ticket,
}: TicketHistoryProps) {
  return (
    <div className="mx-auto w-full border-t-0 shadow-sm">

      <div className="bg-gradient-to-r from-primary/5 to-transparent px-4 pt-0">

        <div className="flex items-center justify-between">

          <div>
            <CardTitle>
              {ticket.human_readable_id}
            </CardTitle>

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
                      {formatDate(
                        message.created_at
                      )}
                    </p>

                  </div>

                </div>

                <p className="whitespace-pre-wrap text-sm leading-6">
                  {message.body}
                </p>

                {message.attachments.length >
                  0 && (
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
                              unoptimized
                              className="rounded-xl border object-cover transition hover:opacity-90"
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
}