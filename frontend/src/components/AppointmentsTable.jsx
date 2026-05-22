import { useState } from "react";

import { updateAppointmentStatus } from "../services/appointmentService";

const statusLabels = {
  WAITING: "Waiting",
  IN_CONSULTATION: "In consultation",
  COMPLETED: "Completed",
  CANCELLED: "Cancelled",
};

export default function AppointmentsTable({
  appointments,
  patientsById,
  doctorsById,
  isLoading,
  onAppointmentUpdated,
}) {
  const [updatingId, setUpdatingId] = useState(null);
  const [error, setError] = useState("");

  async function changeStatus(appointmentId, status) {
    setError("");
    setUpdatingId(appointmentId);

    try {
      const updatedAppointment = await updateAppointmentStatus(appointmentId, status);
      onAppointmentUpdated(updatedAppointment);
    } catch (requestError) {
      setError(requestError.response?.data?.detail ?? "Unable to update appointment.");
    } finally {
      setUpdatingId(null);
    }
  }

  return (
    <section className="rounded-lg border border-slate-200 bg-white shadow-sm">
      <div className="border-b border-slate-200 px-5 py-4">
        <h3 className="text-lg font-semibold text-slate-950">Appointment Queue</h3>
        <p className="mt-1 text-sm text-slate-500">Live queue records from the backend.</p>
      </div>

      {error ? (
        <div className="mx-5 mt-4 rounded-md border border-red-200 bg-red-50 px-3 py-2 text-sm text-red-700">
          {error}
        </div>
      ) : null}

      <div className="overflow-x-auto">
        <table className="min-w-full divide-y divide-slate-200">
          <thead className="bg-slate-100">
            <tr>
              <Column>Patient</Column>
              <Column>Doctor</Column>
              <Column>Priority</Column>
              <Column>Status</Column>
              <Column>Created</Column>
              <Column>Actions</Column>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-100 bg-white">
            {isLoading ? (
              <EmptyRow>Loading appointments...</EmptyRow>
            ) : appointments.length === 0 ? (
              <EmptyRow>No appointments in the queue yet.</EmptyRow>
            ) : (
              appointments.map((appointment) => (
                <tr key={appointment.id} className="hover:bg-slate-50">
                  <Cell>{formatPatient(patientsById.get(appointment.patient_id), appointment)}</Cell>
                  <Cell>{formatDoctor(doctorsById.get(appointment.doctor_id), appointment)}</Cell>
                  <Cell>{priorityLabel(appointment.priority)}</Cell>
                  <Cell>
                    <StatusBadge status={appointment.status} />
                  </Cell>
                  <Cell>{formatDateTime(appointment.created_at)}</Cell>
                  <Cell>
                    <div className="flex flex-wrap gap-2">
                      <ActionButton
                        disabled={appointment.status !== "WAITING" || updatingId === appointment.id}
                        onClick={() => changeStatus(appointment.id, "IN_CONSULTATION")}
                      >
                        Start Consultation
                      </ActionButton>
                      <ActionButton
                        disabled={
                          appointment.status !== "IN_CONSULTATION" || updatingId === appointment.id
                        }
                        onClick={() => changeStatus(appointment.id, "COMPLETED")}
                      >
                        Complete
                      </ActionButton>
                      <ActionButton
                        disabled={
                          ["COMPLETED", "CANCELLED"].includes(appointment.status) ||
                          updatingId === appointment.id
                        }
                        onClick={() => changeStatus(appointment.id, "CANCELLED")}
                      >
                        Cancel
                      </ActionButton>
                    </div>
                  </Cell>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>
    </section>
  );
}

function Column({ children }) {
  return (
    <th className="px-5 py-3 text-left text-xs font-semibold uppercase tracking-wide text-slate-600">
      {children}
    </th>
  );
}

function Cell({ children }) {
  return <td className="whitespace-nowrap px-5 py-4 text-sm text-slate-600">{children}</td>;
}

function EmptyRow({ children }) {
  return (
    <tr>
      <td colSpan="6" className="px-5 py-8 text-center text-sm text-slate-500">
        {children}
      </td>
    </tr>
  );
}

function ActionButton({ children, disabled, onClick }) {
  return (
    <button
      type="button"
      disabled={disabled}
      onClick={onClick}
      className="rounded-md border border-slate-300 px-2.5 py-1.5 text-xs font-medium text-slate-700 hover:bg-slate-100 disabled:cursor-not-allowed disabled:opacity-40"
    >
      {children}
    </button>
  );
}

function StatusBadge({ status }) {
  const styles = {
    WAITING: "bg-amber-50 text-amber-700 ring-amber-200",
    IN_CONSULTATION: "bg-blue-50 text-blue-700 ring-blue-200",
    COMPLETED: "bg-emerald-50 text-emerald-700 ring-emerald-200",
    CANCELLED: "bg-slate-100 text-slate-600 ring-slate-200",
  };

  return (
    <span
      className={`inline-flex rounded-full px-2.5 py-1 text-xs font-medium ring-1 ${
        styles[status] ?? styles.WAITING
      }`}
    >
      {statusLabels[status] ?? status}
    </span>
  );
}

function formatPatient(patient, appointment) {
  if (!patient) {
    return `Patient #${appointment.patient_id}`;
  }

  return `${patient.first_name} ${patient.last_name}`;
}

function formatDoctor(doctor, appointment) {
  if (!doctor) {
    return `Doctor #${appointment.doctor_id}`;
  }

  return doctor.email;
}

function priorityLabel(priority) {
  if (priority >= 2) {
    return "Urgent";
  }

  if (priority === 1) {
    return "High";
  }

  return "Normal";
}

function formatDateTime(value) {
  if (!value) {
    return "";
  }

  return new Intl.DateTimeFormat("en", {
    year: "numeric",
    month: "short",
    day: "2-digit",
    hour: "2-digit",
    minute: "2-digit",
  }).format(new Date(value));
}

