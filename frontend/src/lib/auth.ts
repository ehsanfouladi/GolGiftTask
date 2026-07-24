import { api } from "./api";

export interface LoginPayload {
    email: string;
    password: string;
}

export async function login(data: LoginPayload) {
    await api.post("/auth/login/", data);
}

export async function logout() {
    await api.post("/auth/logout/");
}

export async function me() {
    const response = await api.get("/auth/users/me/");
    return response.data;
}