"use client";

import { useForm } from "react-hook-form";
import { useMutation, useQuery} from "@tanstack/react-query";
import { useRouter } from "next/navigation";

import { createTicket } from "@/lib/tickets";

import {
	Card,
	CardContent,
	CardDescription,
	CardHeader,
	CardTitle,
} from "@/components/ui/card";

import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { Textarea } from "@/components/ui/textarea";
import { Input } from "@/components/ui/input";

import {
	Bike,
	CheckCircle2,
	Clock3,
	Hash,
	Loader2,
	Package,
	Paperclip,
	Phone,
	Send,
	User,
	XCircle,
} from "lucide-react";
import { getOrder } from "@/lib/orders";
// import TicketHistory from "./TicketHistory";

interface FormData {
	body: string;
	attachments: FileList;
}

interface Props {
	orderId: string;
}


type InfoRowProps = {
	icon: React.ReactNode;
	label: string;
	value?: React.ReactNode;
};

const TicketCreateForm = ({ orderId }: Props) => {
	// const router = useRouter();

	const { register, handleSubmit } = useForm<FormData>();
	const router = useRouter();

	const mutation = useMutation({
		mutationFn: createTicket,
		onSuccess: (ticket) => {
			router.push(`/dashboard/tickets/${ticket.id}`);
		},
	});

	const {
		data: order,
		} = useQuery({
		queryKey: ["order", orderId],
		queryFn: () => getOrder(orderId),
	});

	const submit = (data: FormData) => {
		mutation.mutate({
			order: orderId,
			body: data.body,
			attachments: Array.from(data.attachments ?? []),
		});
	};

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
	const plate = order?.shipment?.driver;
	const plateNumber = `${toPersianDigits(plate?.plate_suffix)} ${
		plate?.plate_letter ?? ""
	} ${toPersianDigits(plate?.plate_prefix)} ایران ${toPersianDigits(
		plate?.plate_region,
	)}`;

	const status = statusConfig[order!.status] ?? {
		color: "bg-slate-100 text-slate-700 border-slate-200",
		icon: <Package className="h-4 w-4" />,
	};

	return (
		<>
			<Card className="mx-auto max-w-3xl rounded-2xl border shadow-sm">
				<CardHeader className=" bg-linear-to-r from-primary/5 to-transparent mb-0 py-0">
					<div className="flex items-center justify-between">
						<div>
							<CardTitle>Create Support Ticket</CardTitle>

							<CardDescription className="mt-2">
								{"Describe the issue you're experiencing with this order."}
							</CardDescription>
						</div>

						<Badge variant="secondary" className="rounded-full px-3 py-1">
							<Package className="mr-2 h-4 w-4" />
							Order
						</Badge>
					</div>

					<div className="mt-4 rounded-xl bg-muted/40 p-3 ">
						<div className="justify-between flex">
							<p className="text-xs uppercase tracking-wider text-muted-foreground">
								Order ID
							</p>
							{order && (
								<Badge
									variant="outline"
									className={`gap-1 rounded-full ${status.color}`}>
									{status.icon}
									<span className="capitalize">{order?.status}</span>
								</Badge>
							)}
						</div>

						<p className="mt-1 font-mono text-sm font-medium break-all">
							{order?.human_readable_id}
						</p>
					</div>
				</CardHeader>
				{order?.status === "shipped" && (
					<section className="rounded-2xl bg-muted/30 p-5">
						<div className="mb-5 flex items-center gap-2">
							<User className="h-5 w-5 text-primary" />
							<h2 className="font-semibold">Driver</h2>
						</div>

						<div className="rounded-2xl border bg-background p-6 shadow-sm">
							<div className="flex flex-col gap-5 md:flex-row md:items-center">
								<div className="flex h-16 w-16 items-center justify-center rounded-full bg-primary/10">
									<User className="h-8 w-8 text-primary" />
								</div>

								<div className="flex-1">
									<h3 className="text-xl font-semibold">
										{order.shipment?.driver?.full_name}
									</h3>

									<p className="mt-1 text-muted-foreground">
										<Bike className="mr-1 inline h-4 w-4" />
										{order.shipment?.driver?.vehicle_type} •{" "}
										{order.shipment?.driver?.vehicle_color}
									</p>
								</div>
							</div>

							<div className="mt-6 grid gap-4 md:grid-cols-2">
								<InfoRow
									icon={<Phone className="h-5 w-5" />}
									label="Phone"
									value={order.shipment?.driver?.phone_number || "-"}
								/>

								<InfoRow
									icon={<Hash className="h-5 w-5" />}
									label="پلاک"
									value={
										<span dir="rtl" className="font-semibold tracking-wide">
											{plateNumber}
										</span>
									}
								/>
							</div>
						</div>
					</section>
				)}
				{/* {order?.ticket_id && <TicketHistory ticketId={order!.ticket_id} />} */}

				<CardContent className="pt-6">
					<form onSubmit={handleSubmit(submit)} className="space-y-6">
						{/* Description */}

						<div className="space-y-2">
							<label className="text-sm font-medium">Describe your issue</label>

							<Textarea
								{...register("body", {
									required: true,
								})}
								rows={6}
								placeholder="Explain what happened, include any useful details..."
								className="resize-none rounded-xl"
							/>
						</div>

						{/* Attachments */}

						{order?.status &&
							["shipped", "delivered"].includes(order?.status) && (
								<div className="space-y-2">
									<label className="text-sm font-medium">Attachments</label>

									<div className="rounded-xl border border-dashed p-6">
										<div className="mb-4 flex items-center gap-2 text-muted-foreground">
											<Paperclip className="h-4 w-4" />
											<span className="text-sm">
												Upload screenshots or documents (optional)
											</span>
										</div>

										<Input type="file" multiple accept="image/*" {...register("attachments")} />
									</div>
								</div>
							)}
						{/* Footer */}

						<div className="flex justify-end border-t pt-6">
							<Button
								type="submit"
								disabled={mutation.isPending}
								className="min-w-35 rounded-xl">
								{mutation.isPending ? (
									<>
										<Loader2 className="mr-2 h-4 w-4 animate-spin" />
										Creating...
									</>
								) : (
									<>
										<Send className="mr-2 h-4 w-4" />
										submit
									</>
								)}
							</Button>
						</div>
					</form>
				</CardContent>
			</Card>
		</>
	);
};
function InfoRow({ icon, label, value }: InfoRowProps) {
	return (
		<div className="flex items-center gap-4 rounded-xl bg-background p-4 shadow-sm transition-all duration-200 hover:shadow-md">
			<div className="flex h-11 w-11 items-center justify-center rounded-full bg-primary/10 text-primary">
				{icon}
			</div>

			<div className="min-w-0 flex-1">
				<p className="text-xs font-medium uppercase tracking-wider text-muted-foreground">
					{label}
				</p>

				<p className="mt-1 truncate text-sm font-semibold">{value || "-"}</p>
			</div>
		</div>
	);
}

export default TicketCreateForm;
