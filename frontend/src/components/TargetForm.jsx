import { useState } from "react";
import api from "../services/api";

function TargetForm({ onTargetCreated, setMessage }) {
  const [formData, setFormData] = useState({
    name: "",
    url: "",
    method: "GET",
    expected_status_code: 200,
    check_interval_seconds: 60,
    is_active: true,
  });

  const [submitting, setSubmitting] = useState(false);

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]:
        type === "checkbox"
          ? checked
          : name === "expected_status_code" || name === "check_interval_seconds"
          ? Number(value)
          : value,
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setSubmitting(true);
    setMessage(null);

    try {
      await api.post("/targets/", formData);

      setFormData({
        name: "",
        url: "",
        method: "GET",
        expected_status_code: 200,
        check_interval_seconds: 60,
        is_active: true,
      });

      setMessage({ type: "success", text: "Target created successfully." });
      onTargetCreated();
    } catch (error) {
      console.error("Failed to create target:", error);
      setMessage({ type: "error", text: "Failed to create target." });
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <form className="card form" onSubmit={handleSubmit}>
      <h2>Create Target</h2>

      <div className="form-group">
        <label htmlFor="name">Target Name</label>
        <p className="helper-text">
          A short name to help you identify this website or API.
        </p>
        <input
          id="name"
          name="name"
          placeholder="Google Homepage"
          value={formData.name}
          onChange={handleChange}
          required
        />
      </div>

      <div className="form-group">
        <label htmlFor="url">URL</label>
        <p className="helper-text">
          The full website or API endpoint to monitor, including https://
        </p>
        <input
          id="url"
          name="url"
          placeholder="https://example.com"
          value={formData.url}
          onChange={handleChange}
          required
        />
      </div>

      <div className="form-group">
        <label htmlFor="method">HTTP Method</label>
        <p className="helper-text">
          The type of request sent when checking the target.
        </p>
        <select id="method" name="method" value={formData.method} onChange={handleChange}>
          <option value="GET">GET</option>
        </select>
      </div>

      <div className="form-group">
        <label htmlFor="expected_status_code">Expected Status Code</label>
        <p className="helper-text">
          The response code that should count as a successful check, usually 200.
        </p>
        <input
          id="expected_status_code"
          type="number"
          name="expected_status_code"
          value={formData.expected_status_code}
          onChange={handleChange}
        />
      </div>

      <div className="form-group">
        <label htmlFor="check_interval_seconds">Check Interval (seconds)</label>
        <p className="helper-text">
          How often the system should automatically check this target.
        </p>
        <input
          id="check_interval_seconds"
          type="number"
          name="check_interval_seconds"
          value={formData.check_interval_seconds}
          onChange={handleChange}
        />
      </div>

      <div className="form-group">
        <label className="checkbox-row">
          <input
            type="checkbox"
            name="is_active"
            checked={formData.is_active}
            onChange={handleChange}
          />
          Active
        </label>
        <p className="helper-text">
          Turn this off if you want to keep the target saved but stop monitoring it.
        </p>
      </div>

      <button type="submit" disabled={submitting}>
        {submitting ? "Creating..." : "Create Target"}
      </button>
    </form>
  );
}

export default TargetForm;