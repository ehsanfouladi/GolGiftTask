"use client";

import { useRouter } from "next/navigation";
import { useEffect, ReactNode } from "react";
import { useMe } from "@/hooks/use-me";
import LogoutButton from "@/components/LogoutButton";
import Navbar from "@/components/Navbar";

interface Props {
    children: ReactNode;
}

const AuthGuard = ({ children }: Props) => {
    const router = useRouter();

    const {
        data: user,
        isLoading,
        isError,
    } = useMe();

    useEffect(() => {
        if (!isLoading && (isError || !user)) {
            router.replace("/login");
        }
    }, [isLoading, isError, user, router]);

    if (isLoading) {
        return (
            <div className="flex min-h-screen items-center justify-center">
                Loading...
            </div>
        );
    }

    if (!user) {
        return null;
    }

    return (
        <>
        {/* <Navbar /> */}
    <main className="mx-auto max-w-7xl p-6">

        {children}
    </main>
        </>);
}

export default AuthGuard;