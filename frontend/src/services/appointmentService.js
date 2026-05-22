import axiosClient from "../api/axiosClient";

export async function createAppointment(payload) {
  const response = await axiosClient.post("/appointments", payload);
  return response.data;
}

export async function getAppointments() {
  const response = await axiosClient.get("/appointments");
  return response.data;
}

export async function updateAppointmentStatus(appointmentId, status) {
  const response = await axiosClient.patch(`/appointments/${appointmentId}/status`, {
    status,
  });
  return response.data;
}

