import React, { useState, useEffect, useRef } from "react";

const Simulation = () => {
  const [agents, setAgents] = useState([]);
  const ws = useRef(null);

  useEffect(() => {
    ws.current = new WebSocket("ws://localhost:8000/ws");

    ws.current.onmessage = (event) => {
      setAgents(JSON.parse(event.data));
    };

    return () => {
      ws.current.close();
    };
  }, []);

  return (
    <svg width="800" height="600" style={{ border: "1px solid black" }}>
      {agents.map((agent) => (
        <circle key={agent.id} cx={agent.x} cy={agent.y} r="5" fill="blue" />
      ))}
    </svg>
  );
};

export default Simulation;