function IncidentList({ incidents }) {
  return (
    <div className="card">
      <h2>Incidents</h2>

      {incidents.length === 0 ? (
        <p>No incidents recorded.</p>
      ) : (
        <table className="targets-table">
          <thead>
            <tr>
              <th>Started</th>
              <th>Resolved</th>
              <th>Status</th>
              <th>Failure Count</th>
            </tr>
          </thead>
          <tbody>
            {incidents.map((incident) => (
              <tr key={incident.id}>
                <td>{new Date(incident.started_at).toLocaleString()}</td>
                <td>
                  {incident.resolved_at
                    ? new Date(incident.resolved_at).toLocaleString()
                    : "-"}
                </td>
                <td>{incident.status}</td>
                <td>{incident.failure_count}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
}

export default IncidentList;