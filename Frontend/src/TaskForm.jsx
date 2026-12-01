import { useEffect, useState } from "react";
import { authHeaders } from "./permissions";

// One form for both jobs:
//   - creating a task: pass `project` (no `task`)
//   - editing a task:  pass `task`
function TaskForm({ project, task, user, onSaved, onCancel, onTaskDeleted}) {
  const isEdit = Boolean(task);
  const projectId = project?.id ?? task?.project_id;
  const [name, setName] = useState(task ? task.name : "");
  const [description, setDescription] = useState(task ? task.description : "");
  const [deadline, setDeadline] = useState(task ? task.deadline : "");
  const [startDate, setStartDate] = useState(task ? task.start_date || "" : "");
  const [status, setStatus] = useState(task ? task.status || "Not Started" : "Not Started");
  const [priority, setPriority] = useState(task ? task.priority || "Standard" : "Standard");
  const [selected, setSelected] = useState(
    task
      ? [...(task.workers || []), ...(task.supervisors || []), ...(task.project_managers || [])].map((person) => person.id)
      : []
  );
  const [people, setPeople] = useState([]);
  const [peopleLoaded, setPeopleLoaded] = useState(false);
  const [peopleError, setPeopleError] = useState("");
  const [message, setMessage] = useState("");
  const [saving, setSaving] = useState(false);
  const [confirmDelete, setConfirmDelete] = useState(false);
  const [deleting, setDeleting] = useState(false);

  // Unique ids, in case several forms are open at once
  const idPrefix = isEdit ? `edit-${task.id}` : "new-task";

  // Load the workers and supervisors that tasks can be assigned to
  useEffect(() => {
    let ignore = false;

    fetch(`/api/projects/${projectId}/members`, {
      headers: authHeaders(user),
    })
      .then((response) =>
        response.json().then((data) => ({ ok: response.ok, data }))
      )
      .then(({ ok, data }) => {
        if (ignore) return;

        if (ok) {
          setPeople(data);
        } else {
          setPeopleError(data.message || "Could not load workers and supervisors.");
        }

        setPeopleLoaded(true);
      })
      .catch((error) => {
        console.error(error);

        if (ignore) return;

        setPeopleError("Could not connect to the server.");
        setPeopleLoaded(true);
      });

    return () => {
      ignore = true;
    };
  }, [projectId, user.id, user.role]);

  const workers = people.filter((person) => person.role === "Worker");
  const supervisors = people.filter((person) => person.role === "Supervisor");
  const projectManagers = people.filter((person) => person.role === "Project Manager");
  const canPickPeople = peopleLoaded && !peopleError;

  // Editing any field clears an old error message
  const handleChange = (setter) => (event) => {
    setter(event.target.value);
    setMessage("");
  };

  const togglePerson = (id) => {
    setMessage("");
    setSelected((current) =>
      current.includes(id)
        ? current.filter((personId) => personId !== id)
        : [...current, id]
    );
  };

  const handleSubmit = async (event) => {
    event.preventDefault();

    setMessage("");


    const body = {
      name: name,
      description: description,
      deadline: deadline,
      start_date: startDate,
      status: status,
      priority: priority,
    };


    // If the list of people couldn't be loaded, leave the assignees alone
    if (canPickPeople) {
      body.assignee_ids = selected.filter((id) =>
        people.some((person) => person.id === id)
      );
    }

    setSaving(true);

    try {
      const response = await fetch(
        isEdit
          ? `/api/tasks/${task.id}`
          : `/api/projects/${project.id}/tasks`,
        {
          method: isEdit ? "PUT" : "POST",
          headers: {
            "Content-Type": "application/json",
            ...authHeaders(user),
          },
          body: JSON.stringify(body),
        }
      );

      const data = await response.json();

      if (response.ok) {
        onSaved(data);
      } else {
        setMessage(
          data.message ||
            (isEdit ? "Could not save changes." : "Could not create task.")
        );
      }
    } catch (error) {
      console.error(error);
      setMessage("Could not connect to the server.");
    } finally {
      setSaving(false);
    }
  };

  const deleteTask = async () => {
    setMessage("");
    setDeleting(true);

    try {
      const response = await fetch(`/api/tasks/${task.id}`, {
        method: "DELETE",
        headers: {
          "X-User-Role": user.role,
        },
      });

      const data = await response.json();

      if (response.ok) {
        setConfirmDelete(false);
        onTaskDeleted(task.id);
      } else {
        setMessage(data.message || "Could not delete task.");
      }
    } catch (error) {
      console.error(error);
      setMessage("Could not connect to the server.");
    } finally {
      setDeleting(false);
    }
  };

  const renderPeople = (list, groupLabelId, emptyText) => {
    if (!peopleLoaded) {
      return <div className="assignee-empty">Loading...</div>;
    }

    if (peopleError) {
      return <div className="assignee-empty">{peopleError}</div>;
    }

    if (list.length === 0) {
      return <div className="assignee-empty">{emptyText}</div>;
    }

    return (
      <div
        className="assignee-list"
        role="group"
        aria-labelledby={groupLabelId}
      >
        {list.map((person) => (
          <label className="assignee-option" key={person.id}>
            <input
              type="checkbox"
              checked={selected.includes(person.id)}
              onChange={() => togglePerson(person.id)}
            />

            <span>
              {person.firstname} {person.lastname}
            </span>

            <span className="assignee-id">ID {person.id}</span>
          </label>
        ))}
      </div>
    );
  };

  return (
    <div className="create-task">
      <form onSubmit={handleSubmit} className="project-form">

        <h3 className="form-title">{isEdit ? "Edit Task" : "New Task"}</h3>

        <label htmlFor={`${idPrefix}-name`}>Task Name</label>
        <input
          id={`${idPrefix}-name`}
          type="text"
          value={name}
          onChange={handleChange(setName)}
          required
        />

        <label htmlFor={`${idPrefix}-description`}>Description</label>
        <textarea
          id={`${idPrefix}-description`}
          value={description}
          onChange={handleChange(setDescription)}
        />
        <label htmlFor={`${idPrefix}-start-date`}>
          Start Date
        </label>

        <input
          id={`${idPrefix}-start-date`}
          type="date"
          value={startDate}
          max={deadline || undefined}
          onChange={handleChange(setStartDate)}
        />
        <label htmlFor={`${idPrefix}-deadline`}>Deadline</label>
        <input
          id={`${idPrefix}-deadline`}
          type="date"
          value={deadline}
          onChange={handleChange(setDeadline)}
        />


        <label htmlFor={`${idPrefix}-status`}>
          Task Status
        </label>

        <select
          id={`${idPrefix}-status`}
          value={status}
          onChange={handleChange(setStatus)}
        >
          <option value="Not Started">Not Started</option>
          <option value="In Progress">In Progress</option>
          <option value="On Hold">On Hold</option>
          <option value="Completed">Completed</option>
        </select>

        <label htmlFor={`${idPrefix}-priority`}>
          Task Priority
        </label>

        <select
          id={`${idPrefix}-priority`}
          value={priority}
          onChange={handleChange(setPriority)}
        >
          <option value="Urgent">Urgent</option>
          <option value="High Priority">High Priority</option>
          <option value="Standard">Standard</option>
          <option value="Low Priority">Low Priority</option>
        </select>

        <div className="field-label" id={`${idPrefix}-workers-label`}>
          Assign Workers
        </div>
        {renderPeople(
          workers,
          `${idPrefix}-workers-label`,
          "There are no worker accounts yet."
        )}

        <div className="field-label" id={`${idPrefix}-supervisors-label`}>
          Assign Supervisors
        </div>
        {renderPeople(
          supervisors,
          `${idPrefix}-supervisors-label`,
          "There are no supervisor accounts yet. An admin can give someone the Supervisor role under Role Management."
        )}

        <div className="field-label" id={`${idPrefix}-project-managers-label`}>
          Assign Project Managers
        </div>
        {renderPeople(
          projectManagers,
          `${idPrefix}-project-managers-label`,
          "There are no project manager accounts yet. An admin can give someone the Project Manager role under Role Management."
        )}

        {message && (
          <div className="message-error" role="alert">
            {message}
          </div>
        )}

        <div className="form-actions">
          <button type="submit" disabled={saving}>
            {saving
              ? isEdit
                ? "Saving..."
                : "Creating..."
              : isEdit
              ? "Save Changes"
              : "Create Task"}
          </button>

          <button
            type="button"
            className="secondary"
            onClick={onCancel}
            disabled={saving}
          >
            Cancel
          </button>
          {isEdit && (
            <button
              type="button"
              className="delete-task-button"
              onClick={() => {
                setMessage("");
                setConfirmDelete(true);
              }}
              disabled={saving || deleting}
            >
              Delete Task
            </button>
          )}
        </div>

      </form>
      {confirmDelete && (
        <div className="delete-modal-overlay">
          <div className="delete-modal">

            <h2>Delete Task</h2>

            <p>
              Are you sure you want to delete{" "}
              <strong>{task.name}</strong>?
            </p>

            <p>This action cannot be undone.</p>

            {message && (
              <div className="message-error">{message}</div>
            )}

            <div className="delete-modal-actions">
              <button
                type="button"
                className="action-button secondary"
                onClick={() => setConfirmDelete(false)}
                disabled={deleting}
              >
                Cancel
              </button>

              <button
                type="button"
                className="delete-account-btn"
                onClick={deleteTask}
                disabled={deleting}
              >
                {deleting ? "Deleting..." : "Delete Task"}
              </button>
            </div>

          </div>
        </div>
      )}
    </div>
  );
}

export default TaskForm;
