"use client";

import { useForm } from "react-hook-form";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";

import {
	getTicket,
	createTicketMessage,
	closeTicket,
	createTicket,
} from "@/lib/tickets";
import { getOrder } from "@/lib/orders";

import TicketHistory from "./TicketHistory";

import {
	Card,
	CardContent,
	CardDescription,
	CardHeader,
	CardTitle,
} from "@/components/ui/card";

import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Textarea } from "@/components/ui/textarea";
import { Input } from "@/components/ui/input";

import {
	Bike,
	CheckCircle2,
	Clock3,
	Hash,
	Loader2,
	Package,
	Phone,
	Send,
	User,
	XCircle,
} from "lucide-react";

interface Props {
	ticketId: string;
}

interface FormData {
	body: string;
	attachments: FileList;
}

const statusConfig: Record<
	string,
	{
		color: string;
		icon: React.ReactNode;
	}
> = {
	delivered: {
		color: "bg-emerald-500/10 text-emerald-600 border-emerald-200",
		icon: <CheckCircle2 className="h-4 w-4" />,
	},
	pending: {
		color: "bg-amber-500/10 text-amber-600 border-amber-200",
		icon: <Clock3 className="h-4 w-4" />,
	},
	cancelled: {
		color: "bg-rose-500/10 text-rose-600 border-rose-200",
		icon: <XCircle className="h-4 w-4" />,
	},
};

const toPersianDigits = (value: string | number | undefined | null) =>
	String(value ?? "").replace(/\d/g, (d) => "۰۱۲۳۴۵۶۷۸۹"[Number(d)]);

export default function TicketDetailPage({ ticketId }: Props) {
	const queryClient = useQueryClient();

	const { register, handleSubmit, reset } = useForm<FormData>();

	// -----------------------------
	// Ticket
	// -----------------------------

	const {
		data: ticket,
		isLoading: ticketLoading,
		error: ticketError,
	} = useQuery({
		queryKey: ["ticket", ticketId],
		queryFn: () => getTicket(ticketId),
	});

	// -----------------------------
	// Order
	// -----------------------------

	const { data: order, isLoading: orderLoading } = useQuery({
		queryKey: ["order", ticket?.order],
		queryFn: () => getOrder(ticket!.order),
		enabled: !!ticket,
	});

	// -----------------------------
	// Reply Mutation
	// -----------------------------

	const mutation = useMutation({
		mutationFn: createTicketMessage,

		onSuccess: () => {
			queryClient.invalidateQueries({
				queryKey: ["ticket", ticketId],
			});

			reset();
		},
	});

	const reopenMutation = useMutation({
		mutationFn: createTicket,

		onSuccess: () => {
			queryClient.invalidateQueries({
				queryKey: ["ticket", ticketId],
			});

			reset();
		},
	});

	const submit = (data: FormData) => {
		if (order && ticket?.status === "closed") {
			reopenMutation.mutate({
				order: order.id,
				body: data.body,
				attachments: Array.from(data.attachments ?? []),
			});
			return;
		}

		mutation.mutate({
			ticketId,
			body: data.body,
			attachments: Array.from(data.attachments ?? []),
		});
	};

	const closeMutation = useMutation({
		mutationFn: () => closeTicket(ticketId),

		onSuccess: () => {
			queryClient.invalidateQueries({
				queryKey: ["ticket", ticketId],
			});
		},
	});

	if (ticketLoading || orderLoading) {
		return <div>Loading...</div>;
	}

	if (ticketError || !ticket || !order) {
		return <div>Unable to load ticket.</div>;
	}

	const status = statusConfig[order.status] ?? {
		color: "bg-slate-100 text-slate-700 border-slate-200",
		icon: <Package className="h-4 w-4" />,
	};

	const plate = order.shipment?.driver;

	const plateNumber = `${toPersianDigits(
		plate?.plate_suffix,
	)} ${plate?.plate_letter ?? ""} ${toPersianDigits(
		plate?.plate_prefix,
	)} ایران ${toPersianDigits(plate?.plate_region)}`;

	return (
		<Card className="mx-auto max-w-3xl rounded-2xl shadow-sm">
			<CardHeader className="bg-gradient-to-r from-primary/5 to-transparent">
				<div className="flex justify-between">
					<div>
						<CardTitle>{ticket.human_readable_id}</CardTitle>

						<CardDescription>
							Last Customer Activity:{" "}
							{new Date(ticket.last_customer_activity).toLocaleString()}
						</CardDescription>
					</div>

					<div className="flex items-center gap-2">
						<Badge variant="secondary">
							<Package className="mr-2 h-4 w-4" />
							Order
						</Badge>

						{ticket.status !== "closed" && (
							<Button
								className={"cursor-pointer"}
								variant="destructive"
								size="sm"
								disabled={closeMutation.isPending}
								onClick={() => {
									const confirmed = window.confirm(
										"Are you sure you want to close this ticket?",
									);

									if (confirmed) {
										closeMutation.mutate();
									}
								}}>
								{closeMutation.isPending ? (
									<>
										<Loader2 className="mr-2 h-4 w-4 animate-spin" />
										Closing...
									</>
								) : (
									<>
										<XCircle className="mr-2 h-4 w-4" />
										Close Ticket
									</>
								)}
							</Button>
						)}
					</div>
				</div>

				<div className="mt-5 rounded-xl bg-muted/40 p-3">
					<div className="flex justify-between">
						<p className="text-xs uppercase text-muted-foreground">Order</p>

						<Badge variant="outline" className={status.color}>
							{status.icon}
							{order.status}
						</Badge>
					</div>

					<p className="mt-2 font-mono">{order.human_readable_id}</p>
				</div>
			</CardHeader>

			{order.status === "shipped" && (
				<section className="rounded-2xl bg-muted/30 p-5">
					<div className="mb-5 flex items-center gap-2">
						<User className="h-5 w-5 text-primary" />

						<h2 className="font-semibold">Driver</h2>
					</div>

					<div className="rounded-2xl border bg-background p-6">
						<div className="flex flex-col gap-5 md:flex-row">
							<div className="flex h-16 w-16 items-center justify-center rounded-full bg-primary/10">
								<User className="h-8 w-8 text-primary" />
							</div>

							<div className="flex-1">
								<h3 className="text-xl font-semibold">{plate?.full_name}</h3>

								<p className="mt-2 text-muted-foreground">
									<Bike className="mr-1 inline h-4 w-4" />
									{plate?.vehicle_type} • {plate?.vehicle_color}
								</p>
							</div>
						</div>

						<div className="mt-6 grid gap-4 md:grid-cols-2">
							<InfoRow
								icon={<Phone className="h-5 w-5" />}
								label="Phone"
								value={plate?.phone_number}
							/>

							<InfoRow
								icon={<Hash className="h-5 w-5" />}
								label="Plate"
								value={<span dir="rtl">{plateNumber}</span>}
							/>
						</div>
					</div>
				</section>
			)}

			<TicketHistory ticket={ticket} />

			<CardContent>
				<form onSubmit={handleSubmit(submit)} className="space-y-6">
					<Textarea
						{...register("body", {
							required: true,
						})}
						rows={6}
						placeholder="Write your reply..."
					/>

					{["shipped", "delivered"].includes(order.status) && (
						<Input multiple type="file"  accept="image/*" {...register("attachments")} />
					)}

					{ticket.status === "closed" && ticket.can_be_reopened ? (
						<Button disabled={mutation.isPending} type="submit">
							{mutation.isPending ? (
								<>
									<Loader2 className="mr-2 h-4 w-4 animate-spin" />
									Sending...
								</>
							) : (
								<>
									<Send className="mr-2 h-4 w-4" />
									Re-open
								</>
							)}
						</Button>
					) : (
						<Button disabled={mutation.isPending} type="submit">
							{mutation.isPending ? (
								<>
									<Loader2 className="mr-2 h-4 w-4 animate-spin" />
									Sending...
								</>
							) : (
								<>
									<Send className="mr-2 h-4 w-4" />
									Send
								</>
							)}
						</Button>
					)}
				</form>
			</CardContent>
		</Card>
	);
}

function InfoRow({
	icon,
	label,
	value,
}: {
	icon: React.ReactNode;
	label: string;
	value: React.ReactNode;
}) {
	return (
		<div className="flex items-center gap-4 rounded-xl bg-background p-4 shadow-sm">
			<div className="flex h-11 w-11 items-center justify-center rounded-full bg-primary/10 text-primary">
				{icon}
			</div>

			<div>
				<p className="text-xs uppercase text-muted-foreground">{label}</p>

				<p className="font-semibold">{value || "-"}</p>
			</div>
		</div>
	);
}
