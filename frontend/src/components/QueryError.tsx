"use client";

import { AlertCircle } from "lucide-react";
import { Button } from "@/components/ui/button";

interface QueryErrorProps {
  error: unknown;
  onRetry?: () => void;
}

export default function QueryError({
  error,
  onRetry,
}: QueryErrorProps) {
  const message =
    error instanceof Error
      ? error.message
      : "Something went wrong.";

  return (
    <div className="flex flex-col items-center justify-center rounded-lg border p-8 text-center">
      <AlertCircle className="mb-4 h-10 w-10 text-red-500" />

      <h2 className="text-lg font-semibold">
        Failed to load data
      </h2>

      <p className="mt-2 text-sm text-muted-foreground">
        {message}
      </p>

      {onRetry && (
        <Button
          className="mt-6"
          onClick={onRetry}
        >
          Retry
        </Button>
      )}
    </div>
  );
}