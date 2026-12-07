
import React, { useState } from "react";
import "./App.css";

function App() {
  const [agentInput, setAgentInput] = useState("");
  const [agentResult, setAgentResult] = useState("");

  const [customerId, setCustomerId] = useState("");
  const [churnResult, setChurnResult] = useState("");

  const [revenueInput, setRevenueInput] = useState({
    age: 30,
    monthly_spend: 5000,
    tenure_months: 12,
    support_calls: 2,
    last_purchase_days: 10,
  });

  const [revenueResult, setRevenueResult] = useState("");

  const [ticketText, setTicketText] = useState("");
  const [ticketResult, setTicketResult] = useState("");

  const [resumeText, setResumeText] = useState("");
  const [resumeResult, setResumeResult] = useState("");

  const [approvalAction, setApprovalAction] = useState("");
  const [approvalReason, setApprovalReason] = useState("");
  const [approvalResult, setApprovalResult] = useState(null);
  const [approvalMessage, setApprovalMessage] = useState("");

  const [streamOutput, setStreamOutput] = useState("");
  const [streamLoading, setStreamLoading] = useState(false);

  // RAG Document Q&A
  const [ragQuestion, setRagQuestion] = useState("");
  const [ragResult, setRagResult] = useState(null);
  const [ragLoading, setRagLoading] = useState(false);
  const [ragError, setRagError] = useState("");

  // Business AI Agent
  const runAgent = async () => {
    try {
      setAgentResult("Processing...");

      const response = await fetch("/api/agent/analyze", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ query: agentInput }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || response.status);
      }

      setAgentResult(JSON.stringify(data, null, 2));

    } catch (error) {
      setAgentResult("Error: " + error.message);
    }
  };

  // Churn Prediction
  const predictChurn = async () => {
    try {
      setChurnResult("Processing...");

      const response = await fetch("/api/predict/churn", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ customer_id: customerId }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || response.status);
      }

      setChurnResult(JSON.stringify(data, null, 2));

    } catch (error) {
      setChurnResult("Error: " + error.message);
    }
  };

  // Revenue Prediction
  const predictRevenue = async () => {
    try {
      setRevenueResult("Processing...");

      const response = await fetch("/api/predict/revenue", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(revenueInput),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || response.status);
      }

      setRevenueResult(JSON.stringify(data, null, 2));

    } catch (error) {
      setRevenueResult("Error: " + error.message);
    }
  };

  // Ticket Classification
  const classifyTicket = async () => {
    try {
      setTicketResult("Processing...");

      const response = await fetch("/api/tickets/classify", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ ticket_text: ticketText }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || response.status);
      }

      setTicketResult(JSON.stringify(data, null, 2));

    } catch (error) {
      setTicketResult("Error: " + error.message);
    }
  };

  // Resume Analysis
  const analyzeResume = async () => {
    try {
      setResumeResult("Processing...");

      const response = await fetch("/api/resume/analyze", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ resume_text: resumeText }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || response.status);
      }

      setResumeResult(JSON.stringify(data, null, 2));

    } catch (error) {
      setResumeResult("Error: " + error.message);
    }
  };

  // Human-in-the-Loop Approval
  const requestApproval = async () => {
    try {
      setApprovalMessage("Sending approval request...");

      const response = await fetch("/api/approval/request", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          action: approvalAction,
          reason: approvalReason,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Approval request failed");
      }

      setApprovalResult(data.approval);
      setApprovalMessage(data.message || "Approval request created");

    } catch (error) {
      setApprovalMessage("Error: " + error.message);
    }
  };

  const decideApproval = async (decision) => {
    try {
      setApprovalMessage("Updating approval...");

      const endpoint =
        decision === "approve"
          ? "/api/approval/approve"
          : "/api/approval/reject";

      const response = await fetch(endpoint, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          request_id: approvalResult.request_id,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Approval update failed");
      }

      setApprovalResult(data.request || approvalResult);
      setApprovalMessage(data.message || "Approval updated");

    } catch (error) {
      setApprovalMessage("Error: " + error.message);
    }
  };

  // AI Response Streaming
  const startStreaming = async () => {
    setStreamOutput("");
    setStreamLoading(true);

    try {
      const response = await fetch("/api/stream");

      if (!response.ok) {
        throw new Error("Streaming API failed: " + response.status);
      }

      if (!response.body) {
        throw new Error("Streaming response is not supported");
      }

      const reader = response.body.getReader();
      const decoder = new TextDecoder();

      while (true) {
        const { value, done } = await reader.read();

        if (done) break;

        const chunk = decoder.decode(value, {
          stream: true,
        });

        setStreamOutput((previous) => previous + chunk);
      }

      const remaining = decoder.decode();

      if (remaining) {
        setStreamOutput((previous) => previous + remaining);
      }

    } catch (error) {
      setStreamOutput("Error: " + error.message);

    } finally {
      setStreamLoading(false);
    }
  };

  // RAG Document Q&A
  const askRagQuestion = async () => {
    if (!ragQuestion.trim()) {
      setRagError("Please enter a question.");
      return;
    }

    setRagLoading(true);
    setRagError("");
    setRagResult(null);

    try {
      const response = await fetch("/api/rag/query", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          question: ragQuestion,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          data.detail || `Request failed: ${response.status}`
        );
      }

      setRagResult(data);

    } catch (error) {
      setRagError("Error: " + error.message);

    } finally {
      setRagLoading(false);
    }
  };

  return (
    <div className="dashboard">

      <header className="dashboard-header">
        <h1>Enterprise AI Customer Intelligence Platform</h1>
        <p>
          AI-powered Customer Intelligence & Operations Dashboard
        </p>
      </header>

      {/* 1. Business AI Agent */}
      <section className="section">
        <h2>1. Business AI Agent</h2>

        <textarea
          placeholder="Enter your business query..."
          value={agentInput}
          onChange={(e) => setAgentInput(e.target.value)}
        />

        <button onClick={runAgent}>
          Analyze Business Query
        </button>

        {agentResult && (
          <div className="response-box">
            <h3>Agent Response</h3>
            <pre>{agentResult}</pre>
          </div>
        )}
      </section>

      {/* 2. Churn Prediction */}
      <section className="section">
        <h2>2. Customer Churn Prediction</h2>

        <input
          type="text"
          placeholder="Enter Customer ID"
          value={customerId}
          onChange={(e) => setCustomerId(e.target.value)}
        />

        <button onClick={predictChurn}>
          Predict Churn
        </button>

        {churnResult && (
          <div className="response-box">
            <h3>Churn Result</h3>
            <pre>{churnResult}</pre>
          </div>
        )}
      </section>

      {/* 3. Revenue Prediction */}
      <section className="section">
        <h2>3. Revenue Prediction</h2>

        {Object.entries(revenueInput).map(([key, value]) => (
          <div key={key} className="form-group">
            <label>{key.replaceAll("_", " ")}</label>

            <input
              type="number"
              value={value}
              onChange={(e) =>
                setRevenueInput({
                  ...revenueInput,
                  [key]: Number(e.target.value),
                })
              }
            />
          </div>
        ))}

        <button onClick={predictRevenue}>
          Predict Revenue
        </button>

        {revenueResult && (
          <div className="response-box">
            <h3>Revenue Result</h3>
            <pre>{revenueResult}</pre>
          </div>
        )}
      </section>

      {/* 4. Ticket Classification */}
      <section className="section">
        <h2>4. Support Ticket Classification</h2>

        <textarea
          placeholder="Enter customer support ticket..."
          value={ticketText}
          onChange={(e) => setTicketText(e.target.value)}
        />

        <button onClick={classifyTicket}>
          Classify Ticket
        </button>

        {ticketResult && (
          <div className="response-box">
            <h3>Ticket Result</h3>
            <pre>{ticketResult}</pre>
          </div>
        )}
      </section>

      {/* 5. Resume Analysis */}
      <section className="section">
        <h2>5. AI Resume Analysis</h2>

        <textarea
          placeholder="Paste resume text here..."
          value={resumeText}
          onChange={(e) => setResumeText(e.target.value)}
        />

        <button onClick={analyzeResume}>
          Analyze Resume
        </button>

        {resumeResult && (
          <div className="response-box">
            <h3>Resume Analysis Result</h3>
            <pre>{resumeResult}</pre>
          </div>
        )}
      </section>

      {/* 6. Human-in-the-Loop Approval */}
      <section className="section">
        <h2>6. Human-in-the-Loop Approval</h2>

        <input
          type="text"
          placeholder="Enter action"
          value={approvalAction}
          onChange={(e) => setApprovalAction(e.target.value)}
        />

        <textarea
          placeholder="Enter reason for approval..."
          value={approvalReason}
          onChange={(e) => setApprovalReason(e.target.value)}
        />

        <button onClick={requestApproval}>
          Request Approval
        </button>

        {approvalMessage && <p>{approvalMessage}</p>}

        {approvalResult && (
          <div className="response-box">
            <h3>Approval Details</h3>

            <pre>
              {JSON.stringify(approvalResult, null, 2)}
            </pre>

            {approvalResult.status === "pending" && (
              <div>
                <button onClick={() => decideApproval("approve")}>
                  Approve
                </button>

                <button onClick={() => decideApproval("reject")}>
                  Reject
                </button>
              </div>
            )}
          </div>
        )}
      </section>

      {/* 7. AI Response Streaming */}
      <section className="section">
        <h2>7. AI Response Streaming</h2>

        <p>Watch the response arrive step by step.</p>

        <button
          onClick={startStreaming}
          disabled={streamLoading}
        >
          {streamLoading ? "Streaming..." : "Start Streaming"}
        </button>

        <div className="response-box">
          <h3>Live Response</h3>

          <pre>
            {streamOutput || "Click Start Streaming to begin..."}
          </pre>
        </div>
      </section>

      {/* 8. RAG Document Q&A */}
      <section className="section">
        <h2>8. RAG Document Q&amp;A</h2>

        <p>
          Ask questions about company policies and documents.
        </p>

        <textarea
          placeholder="Example: What is the company refund policy?"
          value={ragQuestion}
          onChange={(e) => setRagQuestion(e.target.value)}
        />

        <button
          onClick={askRagQuestion}
          disabled={ragLoading}
        >
          {ragLoading ? "Searching Documents..." : "Ask RAG"}
        </button>

        {ragError && (
          <div className="response-box">
            <h3>RAG Error</h3>
            <p>{ragError}</p>
          </div>
        )}

        {ragResult && (
          <div className="response-box">
            <h3>AI Answer</h3>

            <p>
              {ragResult.answer || "No answer returned."}
            </p>

            <h3>Source Documents</h3>

            {ragResult.sources?.length > 0 ? (
              <ul>
                {ragResult.sources.map((source, index) => (
                  <li key={`${source}-${index}`}>
                    {source}
                  </li>
                ))}
              </ul>
            ) : (
              <p>No source documents returned.</p>
            )}
          </div>
        )}
      </section>

    </div>
  );
}

export default App;
