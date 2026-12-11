import { useState } from "react";
import { logout } from "./api.js";
import Login from "./pages/Login.jsx";
import Patients from "./pages/Patients.jsx";

// The session is held in memory only, so a page refresh logs the user out.
export default function App() {
  const [session, setSession] = useState(null);

  async function handleLogout() {
    try {
      await logout(session.access_token);
    } finally {
      setSession(null);
    }
  }

  if (!session) return <Login onLogin={setSession} />;

  return (
    <div className="app">
      <header>
        <h1>Simulated Clinic</h1>
        <span>
          {session.full_name} ({session.role.replace("_", " ")})
          <button onClick={handleLogout}>Log out</button>
        </span>
      </header>
      <main>
        <Patients token={session.access_token} />
      </main>
    </div>
  );
}
