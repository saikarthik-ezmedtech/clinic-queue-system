import { useEffect, useState } from "react";

import { createAppointment } from "../services/appointmentService";

const initialForm = {
  patient_id: "",
  doctor_id: "",
  priority: "0",
};

export default function AppointmentForm({ patients, doctors, onAppointmentCreated }) {
  const [form, setForm] = useState(initialForm);
  const [error, setError] = useState("");
  const [isSubmitting, setIsSubmitting] = useState(false);

  useEffect(() => {
    setForm((current) => ({
      ...current,
      doctor_id: current.doctor_id || doctors[0]?.id?.toString() || "",
    }));
  }, [doctors]);

  function updateField(event) {
    setForm((current) => ({
      ...current,
      [event.target.name]: event.target.value,
    }));
  }

  async function handleSubmit(event) {
    event.preventDefault();
    setError("");
    setIsSubmitting(true);

    try {
      const appointment = await createAppointment({
        patient_id: Number(form.patient_id),
        doctor_id: Number(form.doctor_id),
        priority: Number(form.priority),
      });
      onAppointmentCreated(appointment);
      setForm((current) => ({
        ...initialForm,
        doctor_id: current.doctor_id,
      }));
    } catch (requestError) {
      setError(requestError.response?.data?.detail ?? "Unable to create appointment.");
    } finally {
      setIsSubmitting(false);
    }
  }

  return (
    <section className="rounded-lg border border-slate-200 bg-white p-5 shadow-sm">
      <h3 className="text-lg font-semibold text-slate-950">Create Appointment</h3>
      <p className="mt-1 text-sm text-slate-500">Add a patient to the doctor queue.</p>

      {error ? (
        <div className="mt-4 rounded-md border border-red-200 bg-red-50 px-3 py-2 text-sm text-red-700">
          {error}
        </div>
      ) : null}

      <form onSubmit={handleSubmit} className="mt-5 space-y-4">
        <div>
          <label htmlFor="patient_id" className="block text-sm font-medium text-slate-700">
            Patient
          </label>
          <select
            id="patient_id"
            name="patient_id"
            value={form.patient_id}
            onChange={updateField}
            required
            className="mt-2 w-full rounded-md border border-slate-300 px-3 py-2 text-sm outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-100"
          >
            <option value="">Select patient</option>
            {patients.map((patient) => (
              <option key={patient.id} value={patient.id}>
                {patient.first_name} {patient.last_name}
              </option>
            ))}
          </select>
        </div>

        <div>
          <label htmlFor="doctor_id" className="block text-sm font-medium text-slate-700">
            Doctor
          </label>
          <select
            id="doctor_id"
            name="doctor_id"
            value={form.doctor_id}
            onChange={updateField}
            required
            className="mt-2 w-full rounded-md border border-slate-300 px-3 py-2 text-sm outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-100"
          >
            <option value="">Select doctor</option>
            {doctors.map((doctor) => (
              <option key={doctor.id} value={doctor.id}>
                {doctor.email} ({doctor.role})
              </option>
            ))}
          </select>
        </div>

        <div>
          <label htmlFor="priority" className="block text-sm font-medium text-slate-700">
            Priority
          </label>
          <select
            id="priority"
            name="priority"
            value={form.priority}
            onChange={updateField}
            className="mt-2 w-full rounded-md border border-slate-300 px-3 py-2 text-sm outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-100"
          >
            <option value="0">Normal</option>
            <option value="1">High</option>
            <option value="2">Urgent</option>
          </select>
        </div>

        <button
          type="submit"
          disabled={isSubmitting || patients.length === 0 || doctors.length === 0}
          className="w-full rounded-md bg-blue-600 px-4 py-2.5 text-sm font-semibold text-white hover:bg-blue-700 disabled:cursor-not-allowed disabled:bg-blue-300"
        >
          {isSubmitting ? "Creating..." : "Create appointment"}
        </button>
      </form>
    </section>
  );
}

