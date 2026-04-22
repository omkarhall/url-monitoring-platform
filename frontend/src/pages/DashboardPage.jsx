import { useEffect, useState } from "react";
import api from "../services/api";
import TargetForm from "../components/TargetForm";
import TargetList from "../components/TargetList";

function DashboardPage() {
  const [targets, setTargets] = useState([]);
  const [loading, setLoading] = useState(true);
  const [message, setMessage] = useState(null);

  const fetchTargets = async () => {
    setLoading(true);

    try {
      const targetsResponse = await api.get("/targets/");
      const rawTargets = targetsResponse.data;

      const enrichedTargets = await Promise.all(
        rawTargets.map(async (target) => {
          try {
            const checksResponse = await api.get(`/targets/${target.id}/checks`);
            const checks = checksResponse.data;
            const latestCheck = checks.length > 0 ? checks[0] : null;

            let latestStatus = "Unknown";
            if (latestCheck) {
              latestStatus =
                latestCheck.status === "success" ? "Healthy" : "Failing";
            }

            return {
              ...target,
              latestCheck,
              latestStatus,
            };
          } catch (error) {
            console.error(`Failed to fetch checks for target ${target.id}:`, error);
            return {
              ...target,
              latestCheck: null,
              latestStatus: "Unknown",
            };
          }
        })
      );

      setTargets(enrichedTargets);
    } catch (error) {
      console.error("Failed to fetch targets:", error);
      setMessage({ type: "error", text: "Failed to load targets." });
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

      {message && (
        <div className={`message-box ${message.type}`}>
          <span>{message.text}</span>
          <button className="message-close" onClick={() => setMessage(null)}>
            ×
          </button>
        </div>
      )}

      <TargetForm onTargetCreated={fetchTargets} setMessage={setMessage} />

      {loading ? (
        <p>Loading targets...</p>
      ) : (
        <TargetList
          targets={targets}
          onRefresh={fetchTargets}
          setMessage={setMessage}
        />
      )}
    </div>
  );
}

export default DashboardPage;