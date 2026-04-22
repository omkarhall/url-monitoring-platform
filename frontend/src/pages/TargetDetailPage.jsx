import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import api from "../services/api";
import CheckHistory from "../components/CheckHistory";
import IncidentList from "../components/IncidentList";

function TargetDetailPage() {
  const { id } = useParams();

  const [target, setTarget] = useState(null);
  const [checks, setChecks] = useState([]);
  const [incidents, setIncidents] = useState([]);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);

  const fetchData = async (isManualRefresh = false) => {
    if (isManualRefresh) {
      setRefreshing(true);
    } else {
      setLoading(true);
    }

    try {
      const [targetRes, checksRes, incidentsRes] = await Promise.all([
        api.get(`/targets/${id}`),
        api.get(`/targets/${id}/checks`),
        api.get(`/targets/${id}/incidents`),
      ]);

      setTarget(targetRes.data);
      setChecks(checksRes.data);
      setIncidents(incidentsRes.data);
    } catch (error) {
      console.error("Failed to load target details:", error);
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  };

  useEffect(() => {
    fetchData();
  }, [id]);

  if (loading) return <p className="page">Loading target details...</p>;
  if (!target) return <p className="page">Target not found.</p>;

  return (
    <div className="page">
      <div className="page-header-row">
        <Link to="/">← Back to Dashboard</Link>
        <button onClick={() => fetchData(true)} disabled={refreshing}>
          {refreshing ? "Refreshing..." : "Refresh"}
        </button>
      </div>

      <div className="card">
        <h1>{target.name}</h1>
        <p><strong>URL:</strong> {target.url}</p>
        <p><strong>Method:</strong> {target.method}</p>
        <p><strong>Expected Status:</strong> {target.expected_status_code}</p>
        <p><strong>Check Interval:</strong> {target.check_interval_seconds} seconds</p>
        <p><strong>Active:</strong> {target.is_active ? "Yes" : "No"}</p>
        <p>
          <strong>Last Checked:</strong>{" "}
          {target.last_checked_at
            ? new Date(target.last_checked_at).toLocaleString()
            : "Never"}
        </p>
      </div>

      <CheckHistory checks={checks} />
      <IncidentList incidents={incidents} />
    </div>
  );
}

export default TargetDetailPage;