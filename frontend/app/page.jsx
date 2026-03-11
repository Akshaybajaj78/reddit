"use client";

import { useState } from "react";

const BACKEND_URL =
  process.env.NEXT_PUBLIC_BACKEND_URL || "http://localhost:8000";

export default function Home() {
  const [file, setFile] = useState(null);
  const [email, setEmail] = useState("");
  const [status, setStatus] = useState("idle");
  const [message, setMessage] = useState("");

  const onSubmit = async (event) => {
    event.preventDefault();
    if (!file || !email) {
      setStatus("error");
      setMessage("Please select a file and enter an email.");
      return;
    }

    setStatus("loading");
    setMessage("");

    const formData = new FormData();
    formData.append("file", file);
    formData.append("email", email);

    try {
      const response = await fetch(`${BACKEND_URL}/upload`, {
        method: "POST",
        body: formData
      });

      if (!response.ok) {
        const errorPayload = await response.json();
        throw new Error(errorPayload.detail || "Upload failed");
      }

      setStatus("success");
      setMessage("Summary generated and emailed successfully.");
    } catch (error) {
      setStatus("error");
      setMessage(error.message || "Something went wrong.");
    }
  };

  return (
    <main className="container">
      <div className="card">
        <h1>Sales Insight Automator</h1>
        <p>Upload sales data and receive AI summaries by email.</p>

        <form onSubmit={onSubmit} className="form">
          <label className="field">
            <span>Sales file (.csv or .xlsx)</span>
            <input
              type="file"
              accept=".csv,.xlsx"
              onChange={(event) => setFile(event.target.files?.[0] || null)}
            />
          </label>

          <label className="field">
            <span>Recipient email</span>
            <input
              type="email"
              placeholder="you@company.com"
              value={email}
              onChange={(event) => setEmail(event.target.value)}
            />
          </label>

          <button type="submit" disabled={status === "loading"}>
            {status === "loading" ? "Processing..." : "Generate Summary"}
          </button>
        </form>

        {status !== "idle" && (
          <div className={`status ${status}`}>{message}</div>
        )}
      </div>
    </main>
  );
}
