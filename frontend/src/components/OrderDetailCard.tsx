"use client";

import React from "react";
import { useQuery } from "@tanstack/react-query";
import { getOrder } from "@/lib/orders";

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Separator } from "@/components/ui/separator";

import {
	CheckCircle2,
	MapPin,
	Bike,
	User,
	CreditCard,
	Hash,
	Truck,
	StickyNote,
	Phone,
} from "lucide-react";
import Link from "next/link";

type OrderDetailCardProps = {
	id: string;
};

const statusColors: Record<string, string> = {
	delivered: "bg-emerald-500 hover:bg-emerald-500 text-white",
	pending: "bg-amber-500 hover:bg-amber-500 text-white",
	cancelled: "bg-red-500 hover:bg-red-500 text-white",
	processing: "bg-blue-500 hover:bg-blue-500 text-white",
};

export default function OrderDetailCard({ id }: OrderDetailCardProps) {
	const {
		data: order,
		isLoading,
		error,
	} = useQuery({
		queryKey: ["order", id],
		queryFn: () => getOrder(id),
	});

	if (isLoading) {
		return (
			<Card className="w-full max-w-4xl rounded-2xl">
				<CardContent className="flex h-72 items-center justify-center">
					<p className="text-muted-foreground">Loading order...</p>
				</CardContent>
			</Card>
		);
	}

	if (error || !order) {
		return (
			<Card className="w-full max-w-4xl rounded-2xl">
				<CardContent className="flex h-72 items-center justify-center">
					<p className="text-destructive">Unable to load order.</p>
				</CardContent>
			</Card>
		);
	}

	const plate = order?.shipment?.driver;

	const toPersianDigits = (value: string | number | undefined | null) =>
		String(value ?? "").replace(/\d/g, (d) => "۰۱۲۳۴۵۶۷۸۹"[Number(d)]);

	const plateNumber = `${toPersianDigits(plate?.plate_suffix)} ${
		plate?.plate_letter ?? ""
	} ${toPersianDigits(plate?.plate_prefix)} ایران ${toPersianDigits(
		plate?.plate_region,
	)}`;

	return (
		<Card className="w-full max-w-4xl overflow-hidden rounded-2xl border-0 shadow-lg">
			{/* Header */}
			<CardHeader className="border-b bg-gradient-to-r from-primary/10 via-primary/5 to-background">
				<div className="flex flex-col gap-4 md:flex-row md:items-center md:justify-between">
					<div>
						<CardTitle className="text-2xl font-bold">
							{order.human_readable_id}
						</CardTitle>

						<p className="mt-2 text-sm text-muted-foreground">{order.id}</p>
					</div>

					<div className="grid">
						<Badge
							className={`rounded-full px-4 py-2 text-sm capitalize ${
								statusColors[order.status] ??
								"bg-secondary text-secondary-foreground"
							}`}>
							<CheckCircle2 className="mr-2 h-4 w-4" />
							{order.status}
						</Badge>
						{order?.has_ticket ? (
							<Link
								href={`/dashboard/tickets/${order.ticket_id}`}
								className="mt-1 inline-block rounded-full bg-blue-600 px-3 text-center  text-white">
								Open Ticket
							</Link>
						) : (
							<Link
								href={`/dashboard/tickets/create/${order.id}`}
								className="mt-1 inline-block rounded-full bg-blue-600 px-3 text-center  text-white">
								Create Ticket
							</Link>
						)}
					</div>
				</div>
			</CardHeader>

			<CardContent className="space-y-8 p-6">
				{/* Shipment */}

				<section className="rounded-2xl bg-muted/30 p-5">
					<div className="mb-5 flex justify-between items-center gap-2">
						<div className="flex items-center gap-2">
							<Truck className="h-5 w-5 text-primary" />
							<h2 className="font-semibold">Shipment</h2>
						</div>

						<Badge
							variant="outline"
							className="text-green-700 rounded-full px-4 py-2">
							{order.shipment?.status}
						</Badge>
					</div>

					<div className="grid gap-4 md:grid-cols-2">
						<InfoRow
							icon={<MapPin className="h-5 w-5" />}
							label="Address"
							value={order.shipment?.address}
						/>

						<InfoRow
							icon={<CreditCard className="h-5 w-5" />}
							label="Amount"
							value={order.shipment?.amount}
						/>

						<InfoRow
							icon={<Hash className="h-5 w-5" />}
							label="Shipment Status"
							value={order.shipment?.status}
						/>

						<InfoRow
							icon={<StickyNote className="h-5 w-5" />}
							label="Note"
							value={order.shipment?.note || "-"}
						/>
					</div>
				</section>

				<Separator />

				{/* Driver */}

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
			</CardContent>
		</Card>
	);
}

type InfoRowProps = {
	icon: React.ReactNode;
	label: string;
	value?: React.ReactNode;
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
