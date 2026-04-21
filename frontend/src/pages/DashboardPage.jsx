import { useEffect, useState } from "react";
import api from "../services/api";
import TargetForm from "../components/TargetForm";
import TargetList from "../components/TargetList";

function DashboardPage() {
  const [targets, setTargets] = useState([]);
  const [loading, setLoading] = useState(true);

  const fetchTargets = async () => {
    try {
      const response = await api.get("/targets/");
      setTargets(response.data);
    } catch (error) {
      console.error("Failed to fetch targets:", error);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchTargets();
  }, []);

  return (
    <div className="page">
      <h1>URL Monitoring Dashboard</h1>
      <p>Monitor websites and APIs, trigger checks, and inspect incidents.</p>

      <TargetForm onTargetCreated={fetchTargets} />

      {loading ? (
        <p>Loading targets...</p>
      ) : (
        <TargetList targets={targets} onRefresh={fetchTargets} />
      )}
    </div>
  );
}

export default DashboardPage;