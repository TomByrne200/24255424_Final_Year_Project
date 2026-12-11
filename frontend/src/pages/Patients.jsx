import { useEffect, useState } from "react";
import { getPatients } from "../api.js";

export default function Patients({ token }) {
  const [patients, setPatients] = useState([]);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    getPatients(token)
      .then(setPatients)
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false));
  }, [token]);

  if (loading) return <p>Loading patients…</p>;
  if (error) return <p className="error">{error}</p>;

  return (
    <section>
      <h2>Patients ({patients.length})</h2>
      <table>
        <thead>
          <tr>
            <th>IHI</th>
            <th>Name</th>
            <th>Date of birth</th>
            <th>Town</th>
            <th>Medical card</th>
          </tr>
        </thead>
        <tbody>
          {patients.map((p) => (
            <tr key={p.id}>
              <td>{p.ihi}</td>
              <td>
                {p.last_name}, {p.first_name}
              </td>
              <td>{p.date_of_birth}</td>
              <td>
                {p.town}, Co. {p.county}
              </td>
              <td>{p.has_medical_card ? "Yes" : "No"}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}
