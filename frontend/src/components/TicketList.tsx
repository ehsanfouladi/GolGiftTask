"use client";

import { getTickets } from "@/lib/tickets";
import { useQuery } from "@tanstack/react-query";
import Link from "next/link";

const statusColors = {
	pending: "bg-yellow-100 text-yellow-800",
	open: "bg-blue-100 text-blue-800",
	closed: "bg-green-100 text-green-800",
};

const TicketList = () => {
	const {
		data: tickets,
		isLoading,
		error,
	} = useQuery({
		queryKey: ["tickets"],
		queryFn: getTickets,
	});

	if (isLoading) {
		return <div className="p-4">Loading tickets...</div>;
	}

	if (error) {
		return <div className="p-4 text-red-500">Failed to load tickets.</div>;
	}

	return (
		<div className="divide-y rounded-lg border bg-white">
			{tickets?.map((ticket) => (
				<Link
					key={ticket.id}
					href={`/dashboard/tickets/${ticket.id}`}
					className="flex items-center justify-between p-4 transition-colors hover:bg-gray-50">
					<div className="min-w-0 flex-1">
						<div className="flex items-center gap-3">
							<h3 className="font-semibold text-gray-900">
								{ticket.human_readable_id}
							</h3>

							<span
								className={`rounded-full px-2 py-0.5 text-xs font-medium ${
									statusColors[ticket.status as keyof typeof statusColors] ??
									"bg-gray-100 text-gray-700"
								}`}>
								{ticket.status}
							</span>
						</div>

						<p className="mt-1 text-sm text-gray-500">Order: {ticket.order}</p>
					</div>
					{ticket.last_message_at ? (
						<div className="ml-4 text-right">
							<p className="text-sm text-gray-900">
								{new Date(ticket.last_message_at).toLocaleDateString()}
							</p>

							<p className="text-xs text-gray-500">
								{new Date(ticket.last_message_at).toLocaleTimeString([], {
									hour: "2-digit",
									minute: "2-digit",
								})}
							</p>
						</div>
					) : (
						<p className="text-xs text-gray-400">No messages yet</p>
					)}
				</Link>
			))}
		</div>
	);
};

export default TicketList;
