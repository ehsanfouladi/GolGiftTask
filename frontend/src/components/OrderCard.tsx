import { Order } from "@/types/order";
import Link from "next/link";
import {
	ArrowRight,
	CheckCircle2,
	Clock3,
	Package,
	Ticket,
	XCircle,
} from "lucide-react";
import { Badge } from "@/components/ui/badge";
import { Card } from "@/components/ui/card";
import { useRouter } from "next/navigation";

interface Props {
	order: Order;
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

const OrderCard = ({ order }: Props) => {
  const router = useRouter()
	const status = statusConfig[order.status] ?? {
		color: "bg-slate-100 text-slate-700 border-slate-200",
		icon: <Package className="h-4 w-4" />,
	};

  const onCardClick = (order_id) => {
    router.push(`/dashboard/orders/${order.id}`)
  }

	return (
    <>
		<div
			onClick = {onCardClick}
			className="text-lg font-semibold transition-colors hover:text-primary cursor-pointer">
			<Card className="group rounded-2xl border border-border/70 bg-background transition-all duration-200 hover:-translate-y-1 hover:border-primary/30 hover:shadow-lg min-w-full md:min-w-96">
				<div className="space-y-5 p-5">
					{/* Header */}
					<div className="flex items-start justify-between">
						<div>
							{order.human_readable_id}

							<p className="mt-1 text-sm text-muted-foreground">
								Order #{order.id.slice(0, 8)}
							</p>
						</div>

						<Badge
							variant="outline"
							className={`gap-1 rounded-full ${status.color}`}>
							{status.icon}
							<span className="capitalize">{order.status}</span>
						</Badge>
					</div>

					{/* Ticket */}
					<div className="flex items-center justify-between rounded-xl bg-muted/40 px-4 py-3">
						<div className="flex items-center gap-3">
							<div className="rounded-full bg-sky-500/10 p-2 text-sky-600">
								<Ticket className="h-4 w-4" />
							</div>

							<div>
								<p className="text-xs uppercase tracking-wide text-muted-foreground">
									Support Ticket
								</p>

								<p className="font-medium">
									{order.has_ticket ? "Already created" : "No ticket"}
								</p>
							</div>
						</div>

						<Link
							href={`/dashboard/orders/${order.id}/ticket/create`}
							className="inline-flex items-center gap-2 rounded-lg bg-primary px-4 py-2 text-sm font-medium text-primary-foreground transition-colors hover:bg-primary/90">
							{order.has_ticket ? "Open" : "Create"}
							<ArrowRight className="h-4 w-4" />
						</Link>
					</div>
				</div>
			</Card>
		</div>
    </>
	);
};

export default OrderCard;
