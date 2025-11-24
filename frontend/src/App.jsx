import { useState } from 'react';
import './App.css';

function App() {
  const [query, setQuery] = useState("");
  const [result, setResult] = useState("");
  const [loading, setLoading] = useState(false);
  const [status, setStatus] = useState("IDLE");

  const handleResearch = async () => {
    if (!query) return;
    
    setLoading(true);
    setResult("");
    setStatus("INITIALIZING AGENT...");

    try {
      // 1. Talk to your Python Backend
      const response = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ query: query }),
      });

      const data = await response.json();
      
      // 2. Display Result
      setResult(data.response);
      setStatus("MISSION COMPLETE");
    } catch (error) {
      setResult("Error: Is your Python backend running?",{ error });
      setStatus("CONNECTION FAILED");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container">
      <div className="terminal-window">
        <div className="header">
          <div className="dot red"></div>
          <div className="dot yellow"></div>
          <div className="dot green"></div>
          <span className="title">AI_RESEARCHER_V1.exe</span>
        </div>
        
        <div className="content">
          <div className="status-bar">
            STATUS: <span className={loading ? "blink" : ""}>{status}</span>
          </div>

          <div className="input-area">
            <span className="prompt">{">"}</span>
            <input 
              type="text" 
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Enter research mission..." 
              disabled={loading}
              onKeyDown={(e) => e.key === 'Enter' && handleResearch()}
            />
          </div>

          <button onClick={handleResearch} disabled={loading}>
            {loading ? "EXECUTING..." : "DEPLOY AGENT"}
          </button>

          {result && (
            <div className="output-area">
              <pre>{result}</pre>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default App;