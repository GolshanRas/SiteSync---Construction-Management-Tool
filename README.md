# SiteSync - Construction-Management-Tool

## What is SiteSync?

SiteSync is a full-stack web application designed to simplify construction project management by providing a centralized platform for managing projects, tasks, employees, expenses, and project-related requests.

The application allows construction teams to monitor project progress, assign responsibilities, track deadlines, manage budgets and communicate project needs. We implemented a role-based permission system that provides different levels of access to Administrators, Project Managers, Supervisors and Workers based on their responsibilities within the organization.

The application includes a login and registration page, a homepage that provides an overview of the system, and a Manage Projects page where users can access individual construction projects. Each project contains dedicated sections for project overviews, task management, cost tracking, project analytics, and team member management.

SiteSync also includes a request management system that allows employees to submit project-related requests for management review, as well as a Role Management page where Administrators can create accounts, modify employee roles and remove accounts.

## Future Extensions

In the future, we would like to expand SiteSync by introducing more comprehensive management analytics, including project health indicators, upcoming deadlines, employee workload analysis and overall financial performance.

We would also like to implement a recent activity feed that records important actions performed by employees, such as completing tasks, recording expenses, assigning employees and submitting requests.

Additional improvements could include automated notifications for approaching deadlines, overdue tasks, pending requests and projects approaching their allocated budgets. We would also like to introduce document management functionality, allowing construction teams to upload and access blueprints, contracts, invoices, and other project-related documents.

## How to Run
### Backend

1. Open a new terminal and navigate to the backend directory:

   `cd backend`

2. Install the required Python dependencies, including Flask and Flask-CORS:

   `pip install flask flask-cors`

3. Start the backend server:

   `python App.py`
### Frontend

4. Open a terminal and navigate to the frontend directory:

   `cd frontend`

5. Install all required Node.js dependencies:

   `npm install`

6. Start the frontend development server:

   `npm run dev`

7. Open `http://localhost:5173` in your web browser.

The frontend communicates with the Flask backend running on port 8000 through a centralized API proxy. The application uses SQLite to store and retrieve its data.

## How to Use

When opening the application, users are initially directed to the login page, where users can log in using their existing credentials. Only an Administrator role can sign up new users and provide them with their automatically generated user ID.
![login test accounts with different roles](image.png)

After successfully logging in, users are directed to the homepage, which provides an overview of the system, including project statistics, recent projects and shortcuts to relevant features. The navigation bar allows users to access different pages based on their assigned role.

### Project Management

To access construction projects, navigate to the Manage Projects page. Each project is displayed in a card containing its name, description, location, start date, end date and current status.

Selecting the **View Project** button opens the individual project's management page.

Administrators and Project Managers can access the following sections:

- **Overview:** View general project information and performance statistics.
- **Tasks:** Create, edit, assign, delete, and monitor project tasks.
- **Costs:** Manage project budgets, planned costs, and actual expenditures.
- **Dashboard:** Visualize project schedules and performance through charts and Gantt charts.
- **Members:** View and manage employees associated with the project.

Supervisors and Workers have restricted access based on their assigned permissions.

### Task Management

Within the Tasks section, authorized users can create tasks by providing a task name, description, start date, deadline, priority, status, and assigned employees.

Users can also sort and filter tasks based on deadlines, priorities, statuses, and assigned employees.

Workers can view project tasks and update the status of tasks assigned to them without having permission to modify other task details.

### Cost Management

The Costs section allows authorized users to monitor project budgets, record expenses and compare planned costs against actual costs.

Expenses can be organized into categories such as Labour, Materials, Equipment, Travel and Other. This allows management to identify spending patterns, monitor remaining budgets, and determine whether projects are operating within their allocated budgets.

### Project Dashboard

The Project Dashboard provides visual representations of project schedules and task progress. Gantt charts allow management to monitor task durations, identify overlapping activities, and track upcoming deadlines.

### Request Management

The Requests page allows employees to submit project-related requests, such as requests for additional equipment, materials, resources or assistance.

Authorized management personnel can review submitted requests and update their approval status.

### Role Management

Administrators can access the Role Management page to create employee accounts, view account information, modify assigned roles, and delete accounts.

The application supports four user roles:

| Role | Responsibilities |
|---|---|
| Administrator | System administration, account management and project management. |
| Project Manager | Project planning, task management, budget management and project analytics. |
| Supervisor | Task coordination, progress monitoring and expense recording. |
| Worker | Viewing project tasks, updating assigned task statuses and submitting requests. |

## Overview of Submitted Content

The project contains two main directories for the frontend and backend.

The frontend was developed using React, JavaScript, CSS, and Vite. It contains the `App.jsx` file, which manages application navigation and user sessions, and the `App.css` file, which provides styling across the application.

The frontend also includes the following components:

- `ManageProjects.jsx` – Displays existing construction projects.
- `ProjectDetail.jsx` – Provides access to individual project management sections.
- `ProjectOverview.jsx` – Displays project information and statistics.
- `TaskForm.jsx` – Handles task creation and editing.
- `TaskCard.jsx` – Displays individual tasks and their associated information.
- `ProjectCosts.jsx` – Handles budgets, expenses, and financial tracking.
- `ProjectDashboard.jsx` – Displays project analytics and scheduling visualizations.
- `ProjectMembers.jsx` – Handles project member management.
- `RoleManagement.jsx` – Handles employee accounts and role management.
- `Dashboard.jsx` – Displays system-level information and statistics.

The backend was developed using Python, Flask, and SQLite. It contains the `App.py` file, which defines the REST API endpoints and handles communication between the frontend and backend.

The `Database.py` file manages database operations, while `Roles.py` defines the backend role-based permission system.

The SQLite database, `UserData.db`, stores information related to employee accounts, construction projects, tasks, task assignments, planned costs, project expenses and requests.

## Challenges

One of the biggest challenges during development was implementing a consistent role-based permission system across both the frontend and backend. Since each user role has different responsibilities, we needed to ensure that users could only access features and perform operations appropriate to their assigned roles.

Another challenge was managing relationships between different database tables. Projects, tasks, employees, expenses and requests are interconnected, requiring careful handling of database relationships when creating, updating, or deleting records.

We also encountered compatibility issues when running the application on different operating systems. The original backend port conflicted with a service on macOS devices. To resolve this issue, we changed the backend port to 8000 and implemented a centralized API proxy through Vite, eliminating the need to hardcode backend URLs throughout the frontend.

## Successes

One of our biggest successes was integrating multiple construction management features into a single application. Rather than requiring separate tools for scheduling, employee management, budgeting and communication, SiteSync provides a centralized platform where these activities can be managed together.

Another successful implementation was the project cost management system, which allows management to establish project budgets, allocate planned costs across different categories, record actual expenditures, and compare financial performance.

We also successfully implemented interactive Gantt charts, task sorting and filtering, employee assignments and project-specific management sections. These features made the application more organized, interactive and user-friendly.

Throughout development, we improved the user interface by introducing consistent styling, responsive layouts, custom confirmation modals, status indicators, priority labels, and visual representations of project information.

## Technologies Used

### Frontend

- React
- JavaScript
- HTML
- CSS
- Vite
- Node.js and npm

### Backend

- Python
- Flask
- Flask-CORS
- REST APIs
- SQLite

### Development Tools

- Git
- GitHub
- Visual Studio Code


- Golshan Rasoulzadeh
- [Team Member Name]
- [Team Member Name]
