import React from 'react'
import OrderList from "./orders-list";


const OrderPage = () => {

  return (
    <div>
        <h1 className='text-2xl font-bold mb- 6'>
            My Orders
        </h1>

        <OrderList />
    </div>
  )
}

OrderPage.propTypes = {}

export default OrderPage




