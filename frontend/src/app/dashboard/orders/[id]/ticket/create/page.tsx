import TicketCreateForm from "./ticket-create-form";
import TicketHistory from "./TicketHistory";



const CreateTicketPage = async ({
    params,
}: {
    params: Promise<{ id: string }>
}) => {
    const { id } = await params;

    return (
        <>
            <TicketCreateForm orderId={id}/>
        </>
    );
};

export default CreateTicketPage;
