/**
 * Dashboard.jsx
 * Main page for authenticated users.
 * Fetches, creates, updates (toggle complete), and deletes tasks
 * using the /tasks REST endpoints.
 */

import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import apiClient from "../api/axios";
import TaskCard from "../components/TaskCard";
import useAuth from "../hooks/useAuth";

const Dashboard = () => {
  const navigate = useNavigate();
  const { logout } = useAuth();

  // ── State ────────────────────────────────────────────────────────────────
  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  // New-task form state
  const [newTask, setNewTask] = useState({ title: "", description: "" });
  const [creating, setCreating] = useState(false);
  const [formError, setFormError] = useState("");

  // ── Fetch tasks on mount ──────────────────────────────────────────────────
  const fetchTasks = async () => {
    setLoading(true);
    setError("");
    try {
      const response = await apiClient.get("/tasks");
      setTasks(response.data);
    } catch (err) {
      if (err.response?.status === 401) {
        // Token expired / invalid — log the user out
        logout();
        navigate("/login");
      } else {
        setError("Failed to load tasks. Please refresh.");
      }
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchTasks();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  // ── Create task ───────────────────────────────────────────────────────────
  const handleCreate = async (e) => {
    e.preventDefault();
    setFormError("");

    if (!newTask.title.trim()) {
      setFormError("Title is required.");
      return;
    }

    setCreating(true);
    try {
      const response = await apiClient.post("/tasks", newTask);
      setTasks((prev) => [...prev, response.data]);
      setNewTask({ title: "", description: "" }); // reset form
    } catch (err) {
      setFormError(err.response?.data?.detail || "Could not create task.");
    } finally {
      setCreating(false);
    }
  };

  // ── Toggle completion ─────────────────────────────────────────────────────
  const handleToggle = async (task) => {
    try {
      // Send only the field being changed — TaskUpdate is a partial schema
      const response = await apiClient.put(`/tasks/${task.id}`, {
        is_completed: !task.is_completed,
      });
      setTasks((prev) =>
        prev.map((t) => (t.id === task.id ? response.data : t))
      );
    } catch {
      setError("Could not update task.");
    }
  };

  // ── Delete task ───────────────────────────────────────────────────────────
  const handleDelete = async (id) => {
    try {
      await apiClient.delete(`/tasks/${id}`);
      setTasks((prev) => prev.filter((t) => t.id !== id));
    } catch {
      setError("Could not delete task.");
    }
  };

  // ── Render ────────────────────────────────────────────────────────────────
  return (
    <div className="dashboard-container">
      <h1 className="dashboard-title">My Tasks</h1>

      {/* ── Create Task Form ── */}
      <section className="create-task-section">
        <h2>Add a New Task</h2>
        {formError && <div className="alert alert-error">{formError}</div>}

        <form onSubmit={handleCreate} className="create-task-form">
          <input
            type="text"
            placeholder="Task title *"
            value={newTask.title}
            onChange={(e) => setNewTask({ ...newTask, title: e.target.value })}
            className="task-input"
          />
          <input
            type="text"
            placeholder="Description (optional)"
            value={newTask.description}
            onChange={(e) =>
              setNewTask({ ...newTask, description: e.target.value })
            }
            className="task-input"
          />
          <button type="submit" className="btn btn-primary" disabled={creating}>
            {creating ? "Adding…" : "+ Add Task"}
          </button>
        </form>
      </section>

      {/* ── Task List ── */}
      <section className="task-list-section">
        {loading && <p className="loading-text">Loading tasks…</p>}
        {error && <div className="alert alert-error">{error}</div>}

        {!loading && tasks.length === 0 && (
          <p className="empty-text">No tasks yet. Create your first one above!</p>
        )}

        <div className="task-grid">
          {tasks.map((task) => (
            <TaskCard
              key={task.id}
              task={task}
              onDelete={handleDelete}
              onToggle={handleToggle}
            />
          ))}
        </div>
      </section>
    </div>
  );
};

export default Dashboard;
