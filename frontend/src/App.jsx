import { useState } from "react";
import "./App.css";

/* ===========================
   STATUS BADGE
=========================== */

function StatusBadge({ value }) {

  const status = String(value || "").toLowerCase();

  let cls = "badge";

  if (
    status.includes("healthy") ||
    status.includes("running") ||
    status.includes("active") ||
    status.includes("success") ||
    status.includes("ready")
  ) {

    cls += " success";

  } else if (
    status.includes("warning") ||
    status.includes("medium")
  ) {

    cls += " warning";

  } else if (
    status.includes("critical") ||
    status.includes("failed") ||
    status.includes("error") ||
    status.includes("down") ||
    status.includes("notready")
  ) {

    cls += " danger";

  } else {

    cls += " normal";

  }

  return (

    <span className={cls}>
      {value || "N/A"}
    </span>

  );

}

/* ===========================
   RESULT CARD
=========================== */

function ResultCard({ title, value }) {

  if (!value) {

    return (

      <div className="card">

        <h2>{title}</h2>

        <div className="empty">
          No Data
        </div>

      </div>

    );

  }

  return (

    <div className="card">

      <h2>{title}</h2>

      {value.parsed ? (

        Object.entries(value.parsed).map(([key, val]) => (

          <div
            className="row"
            key={key}
          >

            <span className="key">
              {key.replace(/_/g, " ").toUpperCase()}
            </span>

            <span className="value">

              {

                typeof val === "string" &&

                (
                  val.toLowerCase().includes("healthy") ||
                  val.toLowerCase().includes("warning") ||
                  val.toLowerCase().includes("critical") ||
                  val.toLowerCase().includes("failed") ||
                  val.toLowerCase().includes("running") ||
                  val.toLowerCase().includes("success") ||
                  val.toLowerCase().includes("ready")
                )

                  ? <StatusBadge value={val} />

                  : Array.isArray(val)

                    ? (

                      <pre>

                        {JSON.stringify(val, null, 2)}

                      </pre>

                    )

                    : typeof val === "object" && val !== null

                      ? (

                        <pre>

                          {JSON.stringify(val, null, 2)}

                        </pre>

                      )

                      : String(val)

              }

            </span>

          </div>

        ))

      ) : (

        <pre>

          {value.result || "No Output"}

        </pre>

      )}

      <hr />

      <div className="analysis">

        <h3>
          AI Analysis
        </h3>

        <pre>

          {

            typeof value.analysis === "object"

              ? JSON.stringify(value.analysis, null, 2)

              : (value.analysis || "No Analysis")

          }

        </pre>

      </div>

    </div>

  );

}
/* ===========================
   MAIN APP
=========================== */

function App() {

  const [question, setQuestion] = useState("");

  const [loading, setLoading] = useState(false);

  const [data, setData] = useState(null);

  const askAI = async () => {

    if (!question.trim()) return;

    setLoading(true);

    try {

      const res = await fetch(
        "http://127.0.0.1:8000/ask",
        {
          method: "POST",

          headers: {
            "Content-Type": "application/json",
          },

          body: JSON.stringify({
            question,
          }),
        }
      );

      const json = await res.json();

      console.log("Backend Response:", json);

      if (json.success) {

        setData(json.data);

      } else {

        alert("Backend returned an error.");

      }

    } catch (err) {

      console.error(err);

      alert(err.message);

    } finally {

      setLoading(false);

    }

  };

  const results = data?.results || {};

  return (

    <div className="container">

      <header className="header">

        <h1>
          🤖 AI DevOps Command Center
        </h1>

        <p>

          Linux • Kubernetes • Docker • Jenkins •
          Prometheus • Grafana • Elasticsearch

        </p>

      </header>

      <div className="search">

        <input

          value={question}

          placeholder="Ask anything about your infrastructure..."

          onChange={(e) => setQuestion(e.target.value)}

          onKeyDown={(e) => {

            if (e.key === "Enter") {

              askAI();

            }

          }}

        />

        <button

          onClick={askAI}

          disabled={loading}

        >

          {loading ? "Running..." : "Run"}

        </button>

      </div>

      {loading && (

        <div className="loading">

          Running AI Agents...

        </div>

      )}

      {!loading && data && (

        <>{/* ===========================
    DASHBOARD
=========================== */}

<div className="dashboard">

  {/* Linux */}

  <ResultCard
    title="🐧 Linux CPU"
    value={results.linux_cpu}
  />

  <ResultCard
    title="💾 Linux Memory"
    value={results.linux_memory}
  />

  <ResultCard
    title="🗄 Linux Disk"
    value={results.linux_disk}
  />

  {/* Kubernetes */}

  <ResultCard
    title="☸ Kubernetes Nodes"
    value={results.kubernetes_nodes}
  />

  <ResultCard
    title="📦 Kubernetes Pods"
    value={results.kubernetes_pods}
  />

  <ResultCard
    title="🚀 Kubernetes Deployments"
    value={results.kubernetes_deployments}
  />

  <ResultCard
    title="🌐 Kubernetes Services"
    value={results.kubernetes_services}
  />

</div>{/* ===========================
    SUMMARY
=========================== */}

<div className="summary">

  <div className="summary-card">

    <h2>
      📋 Infrastructure Summary
    </h2>

    <table>

      <tbody>

        <tr>
          <td>CPU Usage</td>
          <td>{results.linux_cpu?.parsed?.cpu_usage ?? "N/A"}%</td>
        </tr>

        <tr>
          <td>Memory Usage</td>
          <td>{results.linux_memory?.parsed?.memory_usage ?? "N/A"}%</td>
        </tr>

        <tr>
          <td>Disk Usage</td>
          <td>{results.linux_disk?.parsed?.highest_disk_usage ?? "N/A"}%</td>
        </tr>

        <tr>
          <td>Total Nodes</td>
          <td>{results.kubernetes_nodes?.parsed?.total_nodes ?? "N/A"}</td>
        </tr>

        <tr>
          <td>Ready Nodes</td>
          <td>{results.kubernetes_nodes?.parsed?.ready_nodes ?? "N/A"}</td>
        </tr>

        <tr>
          <td>Running Pods</td>
          <td>{results.kubernetes_pods?.parsed?.running ?? "N/A"}</td>
        </tr>

        <tr>
          <td>Pending Pods</td>
          <td>{results.kubernetes_pods?.parsed?.pending ?? "N/A"}</td>
        </tr>

        <tr>
          <td>Healthy Deployments</td>
          <td>{results.kubernetes_deployments?.parsed?.healthy_deployments ?? "N/A"}</td>
        </tr>

      </tbody>

    </table>

  </div>

  <div className="summary-card">

    <h2>
      ⚡ Quick Health
    </h2>

    <div className="health-grid">

      <div>
        <span>CPU</span>
        <StatusBadge value={results.linux_cpu?.parsed?.health} />
      </div>

      <div>
        <span>Memory</span>
        <StatusBadge value={results.linux_memory?.parsed?.health} />
      </div>

      <div>
        <span>Disk</span>
        <StatusBadge value={results.linux_disk?.parsed?.health} />
      </div>

      <div>
        <span>Nodes</span>
        <StatusBadge value={results.kubernetes_nodes?.parsed?.health} />
      </div>

      <div>
        <span>Pods</span>
        <StatusBadge value={results.kubernetes_pods?.parsed?.health} />
      </div>

      <div>
        <span>Deployments</span>
        <StatusBadge value={results.kubernetes_deployments?.parsed?.health} />
      </div>

    </div>

  </div>

</div>

{/* ===========================
    AI REPORTS
=========================== */}

<div className="bottom-panels">

  <div className="incident-card">

    <h2>
      🚨 AI Incident Report
    </h2>

    <pre className="incident-text">
      {data?.incident || "No Incident Report"}
    </pre>

  </div>

  <div className="incident-card">

    <h2>
      🤖 Executive AI Summary
    </h2>

    <pre className="summary-text">
      {data?.summary || "No Summary Available"}
    </pre>

  </div>

</div>{/* ===========================
    FOOTER
=========================== */}

<footer className="footer">

  <div>

    🤖 AI DevOps Command Center

  </div>

  <div>

    Powered by

    <strong> FastAPI </strong>

    {" | "}

    <strong> React </strong>

    {" | "}

    <strong> Python </strong>

    {" | "}

    <strong> Multi-Agent AI </strong>

  </div>

</footer>

        </>

      )}

    </div>

  );

}

export default App;