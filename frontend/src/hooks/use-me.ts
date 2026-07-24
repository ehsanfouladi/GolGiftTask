"use client";

import { useQuery } from "@tanstack/react-query";
import { me } from "@/lib/auth";

export function useMe() {
    return useQuery({
        queryKey: ["me"],
        queryFn: me,
        retry: false,
    });
}