"use client";

import { useForm } from "react-hook-form";
import { useMutation } from "@tanstack/react-query";
import { createTicket } from "@/lib/tickets";
import { useRouter } from "next/navigation";

interface FormData {
    body: string;
    attachments:FileList;
}

const TicketCreateForm = ({orderId}:{orderId:string}) => {
    
    const router = useRouter();

    const {
        register,
        handleSubmit,
    } = useForm<FormData>();
  
    const mutation = useMutation({
        mutationFn: createTicket,
        onSuccess:(ticket)=>{
            router.push(
                `/dashboard/ticket/${ticket.id}`
            );
        }
    });
    const submit = (data:FormData) => {
        mutation.mutate({
            order:orderId,
            body:data.body,
            attachments: Array.from(
                data.attachments ?? []
            )
        });

    }
    return (
    <div>
        <div>
    Creating ticket for order:

    <strong>
        {orderId}
    </strong>
    </div>
    <form onSubmit={handleSubmit(submit)} className="space-y-4">
        <textarea
            {...register("body")}
            className="border p-2 w-full"
            placeholder="Describe your problem"
        />

        <input
            type="file"
            multiple
            {...register("attachments")}
        />
        <button
            disabled={mutation.isPending}
            className="bg-blue-600 text-white px-4 py-2 disabled:opacity-50"
        >
            Submit

        </button>
    </form>
    </div>
  )
}

export default TicketCreateForm