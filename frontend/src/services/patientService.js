import axiosClient from "../api/axiosClient";

export async function createPatient(payload) {
  const response = await axiosClient.post("/patients", payload);
  return response.data;
}

export async function fetchPatients() {
  const response = await axiosClient.get("/patients");
  return response.data;
}

