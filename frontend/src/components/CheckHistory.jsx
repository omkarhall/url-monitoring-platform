function CheckHistory({ checks }) {
  return (
    <div className="card">
      <h2>Check History</h2>

      {checks.length === 0 ? (
        <p>No checks recorded yet.</p>
      ) : (
        <table className="targets-table">
          <thead>
            <tr>
              <th>Checked At</th>
              <th>Status</th>
              <th>HTTP Code</th>
              <th>Latency (ms)</th>
              <th>Error</th>
            </tr>
          </thead>
          <tbody>
            {checks.map((check) => (
              <tr key={check.id}>
                <td>{new Date(check.checked_at).toLocaleString()}</td>
                <td>{check.status}</td>
                <td>{check.http_status_code ?? "-"}</td>
                <td>{check.response_time_ms ?? "-"}</td>
                <td>{check.error_message ?? "-"}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
}

export default CheckHistory;