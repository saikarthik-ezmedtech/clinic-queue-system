import { useState } from "react";

import { createPatient } from "../services/patientService";

const initialForm = {
  first_name: "",
  last_name: "",
  phone: "",
  dob: "",
  gender: "female",
};

export default function PatientForm({ onPatientCreated }) {
  const [form, setForm] = useState(initialForm);
  const [error, setError] = useState("");
  const [isSubmitting, setIsSubmitting] = useState(false);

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
      const patient = await createPatient(form);
      onPatientCreated(patient);
      setForm(initialForm);
    } catch (requestError) {
      setError(requestError.response?.data?.detail ?? "Unable to create patient.");
    } finally {
      setIsSubmitting(false);
    }
  }

  return (
    <section className="rounded-lg border border-slate-200 bg-white p-5 shadow-sm">
      <h3 className="text-lg font-semibold text-slate-950">Create Patient</h3>
      <p className="mt-1 text-sm text-slate-500">Add a patient before creating appointments.</p>

      {error ? (
        <div className="mt-4 rounded-md border border-red-200 bg-red-50 px-3 py-2 text-sm text-red-700">
          {error}
        </div>
      ) : null}

      <form onSubmit={handleSubmit} className="mt-5 space-y-4">
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-1">
          <TextInput
            label="First name"
            name="first_name"
            value={form.first_name}
            onChange={updateField}
          />
          <TextInput
            label="Last name"
            name="last_name"
            value={form.last_name}
            onChange={updateField}
          />
        </div>

        <TextInput label="Phone" name="phone" value={form.phone} onChange={updateField} />

        <div>
          <label htmlFor="dob" className="block text-sm font-medium text-slate-700">
            Date of birth
          </label>
          <input
            id="dob"
            name="dob"
            type="date"
            value={form.dob}
            onChange={updateField}
            required
            className="mt-2 w-full rounded-md border border-slate-300 px-3 py-2 text-sm outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-100"
          />
        </div>

        <div>
          <label htmlFor="gender" className="block text-sm font-medium text-slate-700">
            Gender
          </label>
          <select
            id="gender"
            name="gender"
            value={form.gender}
            onChange={updateField}
            className="mt-2 w-full rounded-md border border-slate-300 px-3 py-2 text-sm outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-100"
          >
            <option value="female">Female</option>
            <option value="male">Male</option>
            <option value="other">Other</option>
          </select>
        </div>

        <button
          type="submit"
          disabled={isSubmitting}
          className="w-full rounded-md bg-blue-600 px-4 py-2.5 text-sm font-semibold text-white hover:bg-blue-700 disabled:cursor-not-allowed disabled:bg-blue-300"
        >
          {isSubmitting ? "Creating..." : "Create patient"}
        </button>
      </form>
    </section>
  );
}

function TextInput({ label, name, value, onChange }) {
  return (
    <div>
      <label htmlFor={name} className="block text-sm font-medium text-slate-700">
        {label}
      </label>
      <input
        id={name}
        name={name}
        type="text"
        value={value}
        onChange={onChange}
        required
        className="mt-2 w-full rounded-md border border-slate-300 px-3 py-2 text-sm outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-100"
      />
    </div>
  );
}

