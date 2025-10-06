# Agent-Based Simulation Visualizer

This project demonstrates a simple agent-based simulation visualized in real-time using a Python backend and a React frontend.

## About the Project

The backend is built with **FastAPI** and uses WebSockets to stream the simulation state to the frontend. The frontend is a **React** application built with **Vite** that visualizes the agents using SVG.

## Getting Started

Follow these instructions to get the project up and running on your local machine.

### Prerequisites

- **Python 3.7+**
- **Node.js 14+** and **npm**

### Installation

1.  **Clone the repository:**

    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Set up the backend:**

    ```bash
    cd backend
    pip install -r requirements.txt
    ```

3.  **Set up the frontend:**

    ```bash
    cd frontend/simulation-visualizer
    npm install
    ```

## Usage

1.  **Start the backend server:**

    Navigate to the `backend` directory and run the following command:

    ```bash
    uvicorn main:app --reload
    ```

    The server will start on `http://localhost:8000`.

2.  **Start the frontend development server:**

    In a new terminal, navigate to the `frontend/simulation-visualizer` directory and run:

    ```bash
    npm run dev
    ```

    The application will be available at `http://localhost:5173`.

3.  **View the simulation:**

    Open your web browser and navigate to `http://localhost:5173` to see the agents in action.