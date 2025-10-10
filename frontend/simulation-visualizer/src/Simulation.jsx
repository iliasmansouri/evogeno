import React, { useState, useEffect, useRef } from "react";

const Simulation = () => {
  const [agents, setAgents] = useState([]);
  const [isConnected, setIsConnected] = useState(false);
  const [error, setError] = useState(null);
  const ws = useRef(null);

  useEffect(() => {
    ws.current = new WebSocket("ws://localhost:8000/ws");

    ws.current.onopen = () => {
      console.log("WebSocket connected");
      setIsConnected(true);
      setError(null);
    };

    ws.current.onmessage = (event) => {
      setAgents(JSON.parse(event.data));
    };

    ws.current.onclose = () => {
      console.log("WebSocket disconnected");
      setIsConnected(false);
    };

    ws.current.onerror = (event) => {
      console.error("WebSocket error:", event);
      setIsConnected(false);
      setError("WebSocket connection failed. Please check the backend server and console for more details.");
    };

    return () => {
      ws.current.close();
    };
  }, []);

  return (
    <div>
      {!isConnected && <div>Connecting to simulation...</div>}
      {error && <div style={{ color: "red" }}>{error}</div>}
      <svg width="800" height="600" style={{ border: "1px solid black" }}>
        {agents.map((agent) => (
          <circle key={agent.id} cx={agent.x} cy={agent.y} r="5" fill="blue" />
        ))}
      </svg>
    </div>
  );
};

export default Simulation;