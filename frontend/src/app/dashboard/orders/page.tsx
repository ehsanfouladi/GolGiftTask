import React from 'react'
import PropTypes from 'prop-types'
import OrderList from "./orders-list";


const OrderPage = () => {

  return (
    <main className='p-8'>
        <h1 className='text-2xl font-bold mb- 6'>
            My Orders
        </h1>

        <OrderList />
    </main>
  )
}

OrderPage.propTypes = {}

export default OrderPage




