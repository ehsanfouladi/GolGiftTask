"use client";


import { login } from '@/lib/auth';
import { useMutation } from '@tanstack/react-query';
import { useRouter } from 'next/navigation';
import React from 'react'
import { useForm } from 'react-hook-form';


interface LoginFormData {
    email: string;
    password: string;
}


const LoginForm = () => {
    const router = useRouter();
    const {
        register,
        handleSubmit,
        formState: {errors},
    } = useForm<LoginFormData>();

    const mutation = useMutation({
        mutationFn: login,
        onSuccess: () => {
            router.push("/dashboard/orders");
        }
    });

    const onSubmit = (data: LoginFormData) => {
        mutation.mutate(data);
    };

  return (
    <form 
        onSubmit={handleSubmit(onSubmit)}
        className='w-full max-w-md rounded-lg bg-white p-8 shadow'
    >
        <h1 className="mab-6 text-wxl font-bold">
            Login
        </h1>
        <div className='mb-4'>
            <label >Email</label>
            <input 
                type="email"
                {...register("email", {
                    required: "Email is required",
                })}
                className="mt-1 w-full rounded border p-2" 
            />

            {errors.email && (
                <p className="mt-1 text-sm text-red-600">
                    {errors.email.message}
                </p>
            )}
        </div>

        <div className="mb-6">
            <label>Password</label>
            <input 
                type='password'
                {...register("password", {
                    required: "Password is required.",
                })}
                className='mt-1 w-full rounded border p-2'
            />

            {errors.password && (
                <p className="mt-1 text-sm text-red-600">
                    {errors.password.message}
                </p>
            )}

        </div>

        <button
            type='submit'
            disabled={mutation.isPending}
            className='w-full rounded bg-blue-600 py-2 text-white disabled:opacity-50'
        >Submit</button>
        {mutation.isError && (
            <p className="mt-4 text-red-600">
                {(mutation.error as any)?.response?.data?.detail ?? "Login Failed"}
            </p>
        )}

    </form>
  )
}

export default LoginForm