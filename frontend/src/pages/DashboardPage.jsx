import { useEffect, useMemo, useState } from "react";

import AppointmentForm from "../components/AppointmentForm";
import AppointmentsTable from "../components/AppointmentsTable";
import PatientForm from "../components/PatientForm";
import PatientsTable from "../components/PatientsTable";
import { useAuth } from "../context/AuthContext";
import { getAppointments } from "../services/appointmentService";
import { fetchPatients } from "../services/patientService";
import { connectQueueWebSocket } from "../services/queueWebSocketService";

export default function DashboardPage() {
  const { currentUser } = useAuth();
  const [patients, setPatients] = useState([]);
  const [appointments, setAppointments] = useState([]);
  const [isLoadingPatients, setIsLoadingPatients] = useState(true);
  const [isLoadingAppointments, setIsLoadingAppointments] = useState(true);
  const [error, setError] = useState("");
  const doctors = useMemo(() => (currentUser ? [currentUser] : []), [currentUser]);
  const patientsById = useMemo(
    () => new Map(patients.map((patient) => [patient.id, patient])),
    [patients],
  );
  const doctorsById = useMemo(
    () => new Map(doctors.map((doctor) => [doctor.id, doctor])),
    [doctors],
  );

  async function loadPatients() {
    try {
      setError("");
      setIsLoadingPatients(true);
      const data = await fetchPatients();
      setPatients(data);
    } catch (requestError) {
      setError(requestError.response?.data?.detail ?? "Unable to load patients.");
    } finally {
      setIsLoadingPatients(false);
    }
  }

  async function loadAppointments() {
    try {
      setError("");
      setIsLoadingAppointments(true);
      const data = await getAppointments();
      setAppointments(data);
    } catch (requestError) {
      setError(requestError.response?.data?.detail ?? "Unable to load appointments.");
    } finally {
      setIsLoadingAppointments(false);
    }
  }

  useEffect(() => {
    loadPatients();
    loadAppointments();
  }, []);

  useEffect(() => {
    // Realtime queue lifecycle:
    // 1. Dashboard opens one WebSocket connection.
    // 2. Backend broadcasts QUEUE_UPDATED when appointment data changes.
    // 3. React refetches appointments and state updates refresh the table.
    const socket = connectQueueWebSocket({
      onQueueUpdated: loadAppointments,
      onError: setError,
    });

    return () => {
      socket.close();
    };
  }, []);

  function handlePatientCreated(patient) {
    setPatients((current) => [patient, ...current]);
  }

  function handleAppointmentCreated(appointment) {
    setAppointments((current) => [appointment, ...current]);
  }

  function handleAppointmentUpdated(updatedAppointment) {
    setAppointments((current) =>
      current.map((appointment) =>
        appointment.id === updatedAppointment.id ? updatedAppointment : appointment,
      ),
    );
  }

  return (
    <div className="space-y-6">
      <section className="rounded-lg border border-slate-200 bg-white p-6 shadow-sm">
        <p className="text-sm font-medium text-blue-700">Dashboard</p>
        <h2 className="mt-2 text-2xl font-semibold text-slate-950">
          Welcome, {currentUser?.email}
        </h2>
        <p className="mt-2 max-w-2xl text-sm text-slate-500">
          Create patient records, add appointments, and move patients through the clinic queue.
        </p>
      </section>

      {error ? (
        <div className="rounded-md border border-red-200 bg-red-50 px-4 py-3 text-sm text-red-700">
          {error}
        </div>
      ) : null}

      <div className="grid gap-6 lg:grid-cols-[360px_1fr]">
        <PatientForm onPatientCreated={handlePatientCreated} />
        <PatientsTable patients={patients} isLoading={isLoadingPatients} />
      </div>

      <div className="grid gap-6 lg:grid-cols-[360px_1fr]">
        <AppointmentForm
          patients={patients}
          doctors={doctors}
          onAppointmentCreated={handleAppointmentCreated}
        />
        <AppointmentsTable
          appointments={appointments}
          patientsById={patientsById}
          doctorsById={doctorsById}
          isLoading={isLoadingAppointments}
          onAppointmentUpdated={handleAppointmentUpdated}
        />
      </div>
    </div>
  );
}
