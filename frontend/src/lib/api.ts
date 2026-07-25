import axios, {
  AxiosError,
  InternalAxiosRequestConfig,
} from "axios";
import { toast } from "sonner";

interface RetryRequestConfig extends InternalAxiosRequestConfig {
  _retry?: boolean;
}

export const api = axios.create({
  baseURL:
    process.env.NEXT_PUBLIC_API_URL ??
    "http://localhost:8000/api",
  withCredentials: true,
});

let refreshPromise: Promise<void> | null = null;

async function refreshAccessToken() {
  if (!refreshPromise) {
    refreshPromise = api
      .post("/auth/refresh/")
      .then(() => undefined)
      .finally(() => {
        refreshPromise = null;
      });
  }

  return refreshPromise;
}

api.interceptors.response.use(
  (response) => response,

  async (error: AxiosError) => {
    const originalRequest = error.config as RetryRequestConfig;

    if (
      error.response?.status === 401 &&
      originalRequest &&
      !originalRequest._retry &&
      !originalRequest.url?.includes("/auth/login") &&
      !originalRequest.url?.includes("/auth/refresh")
    ) {
      originalRequest._retry = true;

      try {
        await refreshAccessToken();
        return api(originalRequest);
      } catch {
        window.location.href = "/login";
        return Promise.reject(error);
      }
    }

    // Show a toast unless explicitly disabled
    if (!originalRequest?.headers?.["x-silent"]) {
      const data = error.response?.data as
        | { detail?: string; message?: string }
        | undefined;

      toast.error(
        data?.detail ??
          data?.message ??
          "Something went wrong. Please try again."
      );
    }

    return Promise.reject(error);
  }
);