import axiosClient from "../api/axiosClient";

export async function loginUser({ email, password }) {
  const formData = new URLSearchParams({
    grant_type: "password",
    username: email,
    password,
  });

  const response = await axiosClient.post("/auth/login", formData.toString(), {
    headers: {
      "Content-Type": "application/x-www-form-urlencoded",
    },
  });

  return response.data;
}

export async function fetchCurrentUser() {
  const response = await axiosClient.get("/users/me");
  return response.data;
}
