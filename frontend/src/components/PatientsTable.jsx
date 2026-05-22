export default function PatientsTable({ patients, isLoading }) {
  return (
    <section className="rounded-lg border border-slate-200 bg-white shadow-sm">
      <div className="border-b border-slate-200 px-5 py-4">
        <h3 className="text-lg font-semibold text-slate-950">Patients</h3>
        <p className="mt-1 text-sm text-slate-500">Recently created patient records.</p>
      </div>

      <div className="overflow-x-auto">
        <table className="min-w-full divide-y divide-slate-200">
          <thead className="bg-slate-100">
            <tr>
              <Column>Name</Column>
              <Column>Phone</Column>
              <Column>DOB</Column>
              <Column>Gender</Column>
              <Column>Created</Column>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-100 bg-white">
            {isLoading ? (
              <tr>
                <td colSpan="5" className="px-5 py-8 text-center text-sm text-slate-500">
                  Loading patients...
                </td>
              </tr>
            ) : patients.length === 0 ? (
              <tr>
                <td colSpan="5" className="px-5 py-8 text-center text-sm text-slate-500">
                  No patients created yet.
                </td>
              </tr>
            ) : (
              patients.map((patient) => (
                <tr key={patient.id} className="hover:bg-slate-50">
                  <Cell>
                    <span className="font-medium text-slate-900">
                      {patient.first_name} {patient.last_name}
                    </span>
                  </Cell>
                  <Cell>{patient.phone}</Cell>
                  <Cell>{patient.dob}</Cell>
                  <Cell>
                    <span className="capitalize">{patient.gender}</span>
                  </Cell>
                  <Cell>{formatDate(patient.created_at)}</Cell>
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

function formatDate(value) {
  if (!value) {
    return "";
  }

  return new Intl.DateTimeFormat("en", {
    year: "numeric",
    month: "short",
    day: "2-digit",
  }).format(new Date(value));
}

