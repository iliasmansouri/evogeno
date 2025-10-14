import React, { useState, useEffect, useRef } from "react";

const Simulation = () => {
  const [agents, setAgents] = useState([]);
  const [isConnected, setIsConnected] = useState(false);
  const [error, setError] = useState(null);
  const [params, setParams] = useState({
    nAgents: 500,
    xSize: 128,
    ySize: 128,
    simulationType: "basic_evolution",
  });
  const ws = useRef(null);

  const connect = () => {
    const query = new URLSearchParams(params).toString();
    ws.current = new WebSocket(`ws://localhost:8000/ws?${query}`);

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
  };

  const disconnect = () => {
    if (ws.current) {
      ws.current.close();
    }
  };

  const handleParamChange = (e) => {
    setParams({ ...params, [e.target.name]: e.target.value });
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    disconnect();
    connect();
  };

  useEffect(() => {
    connect();
    return () => {
      disconnect();
    };
  }, []);

  const renderAgent = (agent) => {
    let color = "blue";
    if (agent.type === "food") {
      color = "green";
    } else if (agent.type === "predator") {
      color = "red";
    }
    return <circle key={agent.id} cx={agent.x * 4} cy={agent.y * 4} r="2" fill={color} />;
  };

  return (
    <div>
      <form onSubmit={handleSubmit}>
        <label>
          Simulation Type:
          <select
            name="simulationType"
            value={params.simulationType}
            onChange={handleParamChange}
          >
            <option value="basic_evolution">Basic Evolution</option>
            <option value="resource_scarcity">Resource Scarcity</option>
            <option value="predator_prey">Predator-Prey</option>
          </select>
        </label>
        <label>
          Number of Agents:
          <input
            type="number"
            name="nAgents"
            value={params.nAgents}
            onChange={handleParamChange}
          />
        </label>
        <label>
          X Size:
          <input
            type="number"
            name="xSize"
            value={params.xSize}
            onChange={handleParamChange}
          />
        </label>
        <label>
          Y Size:
          <input
            type="number"
            name="ySize"
            value={params.ySize}
            onChange={handleParamChange}
          />
        </label>
        <button type="submit">Run Simulation</button>
      </form>
      {!isConnected && <div>Connecting to simulation...</div>}
      {error && <div style={{ color: "red" }}>{error}</div>}
      <svg width={params.xSize * 4} height={params.ySize * 4} style={{ border: "1px solid black" }}>
        {agents.map(renderAgent)}
      </svg>
    </div>
  );
};

export default Simulation;