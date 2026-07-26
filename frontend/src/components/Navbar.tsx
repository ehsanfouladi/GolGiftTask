"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { Package, Ticket, Gift } from "lucide-react";

import { Button } from "@/components/ui/button";
import LogoutButton from "./LogoutButton";
import { me } from "@/lib/auth";
import { useQuery } from "@tanstack/react-query";

const links = [
	{
		href: "/dashboard/orders",
		label: "Orders",
		icon: Package,
	},
	{
		href: "/dashboard/tickets",
		label: "Tickets",
		icon: Ticket,
	},
];

export default function Navbar() {
	const pathname = usePathname();
    // const {data:userMe, isLoading, error }=useQuery({
    //     queryKey:["me"],
    //     queryFn: me,
    // })

	return (
		<header className="sticky top-0 z-50 border-b bg-background/95 backdrop-blur">
			<div className="mx-auto flex h-16 max-w-7xl items-center justify-between px-6">
				<Link
					href="/dashboard/orders"
					className="flex items-center gap-2 font-semibold">
					<Gift className="h-5 w-5 text-primary" />
					<span>GolGift</span>
				</Link>

				<nav className="flex items-center gap-2">
					{links.map(({ href, label, icon: Icon }) => (
						<Link href={href} key={href}>
							<Button variant={pathname.startsWith(href) ? "default" : "ghost"} className={"cursor-pointer"}>
								<Icon className="mr-2 h-4 w-4" />
								{label}
							</Button>
						</Link>
					))}
                    <span className="font-bold text-sm ">

                    {/* {userMe && userMe?.first_name ? userMe?.first_name : userMe?.email } */}
                    </span>
                    <LogoutButton />
				</nav>
			</div>
		</header>
	);
}
