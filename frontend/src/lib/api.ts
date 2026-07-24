import axios from "axios";

export const api = axios.create({
    baseURL:
    process.env.NEXT_PUBLIC_API_URL ||
    "http://localhost:8000/api",
    withCredentials: true,
});

let isRefreshing = false;

api.interceptors.response.use(
    response => response,

    async error => {
        const originalRequest = error.config;

        if (
            error.response?.status === 401 &&
            !originalRequest._retry
        ){
            originalRequest._retry = true;

            if(!isRefreshing){
                isRefreshing = true;

                try {
                    await api.post("/auth/refresh/");
                } finally {
                    isRefreshing = false;
                }
            }
            return api(originalRequest);
        }
        return Promise.reject(error)
    }

);