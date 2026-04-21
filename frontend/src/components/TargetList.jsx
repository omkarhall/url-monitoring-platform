import { Link } from "react-router-dom";
import api from "../services/api";

function TargetList({ targets, onRefresh }) {
  const handleRunCheck = async (targetId) => {
    try {
      await api.post(`/targets/${targetId}/check-now`);
      alert("Check queued successfully");
      onRefresh();
    } catch (error) {
      console.error("Failed to queue check:", error);
      alert("Failed to queue check");
    }
  };

  if (targets.length === 0) {
    return <p>No targets yet. Create one above.</p>;
  }

  return (
    <div className="card">
      <h2>Targets</h2>
      <table className="targets-table">
        <thead>
          <tr>
            <th>Name</th>
            <th>URL</th>
            <th>Method</th>
            <th>Expected</th>
            <th>Interval</th>
            <th>Active</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          {targets.map((target) => (
            <tr key={target.id}>
              <td>{target.name}</td>
              <td>{target.url}</td>
              <td>{target.method}</td>
              <td>{target.expected_status_code}</td>
              <td>{target.check_interval_seconds}s</td>
              <td>{target.is_active ? "Yes" : "No"}</td>
              <td className="actions-cell">
                <button onClick={() => handleRunCheck(target.id)}>Run Check</button>
                <Link to={`/targets/${target.id}`}>View Details</Link>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default TargetList;