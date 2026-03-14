/**
 * TaskCard.jsx
 * Reusable component to display a single task item.
 * Accepts the task object and callbacks for edit and delete.
 *
 * Props:
 *  - task       : { id, title, description, is_completed }
 *  - onDelete   : (id) => void
 *  - onToggle   : (task) => void   (toggle is_completed)
 */

const TaskCard = ({ task, onDelete, onToggle }) => {
  return (
    <div className={`task-card ${task.is_completed ? "completed" : ""}`}>
      {/* Task title + completion badge */}
      <div className="task-card-header">
        <h3 className="task-title">{task.title}</h3>
        <span className={`task-badge ${task.is_completed ? "done" : "pending"}`}>
          {task.is_completed ? "Done" : "Pending"}
        </span>
      </div>

      {/* Optional description */}
      {task.description && (
        <p className="task-description">{task.description}</p>
      )}

      {/* Actions */}
      <div className="task-actions">
        <button
          className="btn btn-secondary"
          onClick={() => onToggle(task)}
          title={task.is_completed ? "Mark as pending" : "Mark as done"}
        >
          {task.is_completed ? "↩ Undo" : "✔ Complete"}
        </button>
        <button
          className="btn btn-danger"
          onClick={() => onDelete(task.id)}
          title="Delete task"
        >
          🗑 Delete
        </button>
      </div>
    </div>
  );
};

export default TaskCard;
