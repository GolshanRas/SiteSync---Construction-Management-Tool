
import sqlite3
from pathlib import Path
from datetime import date, timedelta

DB_PATH = Path(__file__).parent / "UserData.db"

if not DB_PATH.exists():
    raise FileNotFoundError("UserData.db does not exist.")

con = sqlite3.connect(DB_PATH)
con.execute("PRAGMA foreign_keys = ON")
query = con.cursor()

# Fixed demonstration date
today = date(2026, 11, 30)


def day(offset):
    return (today + timedelta(days=offset)).isoformat()


def cents(amount):
    return round(amount * 100)


# ==========================================
# 1. ACCOUNTS
# ==========================================

accounts = [
    ("Sara", "Mercer", "Admin"),
    ("Max", "Chen", "Admin"),

    ("Ronald", "McNuggets", "Project Manager"),
    ("Emily", "Carter", "Project Manager"),
    ("Daniel", "Mitchell", "Project Manager"),

    ("Mike", "Rahimi", "Supervisor"),
    ("David", "Wilson", "Supervisor"),
    ("Jessica", "Patel", "Supervisor"),

    ("Ben", "Dover", "Worker"),
    ("William", "Jefferson", "Worker"),
    ("Alex", "Rogers", "Worker"),
    ("Lucas", "Martin", "Worker"),
    ("Ethan", "Brown", "Worker"),
    ("Sofia", "Garcia", "Worker"),
    ("Noah", "Thompson", "Worker")
]

account_ids = {}

try:

    for firstname, lastname, role in accounts:

        query.execute("""
            SELECT id FROM Account
            WHERE firstname = ? COLLATE NOCASE
            AND lastname = ? COLLATE NOCASE
        """, (firstname, lastname))

        existing = query.fetchone()

        if existing:
            account_id = existing[0]

        else:
            query.execute("""
                INSERT INTO Account
                (firstname, lastname, role, password)
                VALUES (?, ?, ?, ?)
            """, (
                firstname,
                lastname,
                role,
                "Demo123"
            ))

            account_id = query.lastrowid

        account_ids[firstname] = account_id


    # ==========================================
    # 2. PROJECTS
    # ==========================================

    projects = [
        (
            "Pinnacle One Yonge",
            "Interior construction, electrical installation "
            "and mechanical systems for residential floors.",
            "1 Yonge Street, Toronto, ON",
            "2026-09-01",
            "2027-03-31",
            "Active",
            4500000
        ),
        (
            "CIBC Square",
            "Commercial office fit-out, interior partitions, "
            "lighting and HVAC installation.",
            "141 Bay Street, Toronto, ON",
            "2026-08-01",
            "2027-01-31",
            "Active",
            2800000
        ),
        (
            "The One",
            "Structural reinforcement, exterior glazing "
            "and mechanical infrastructure installation.",
            "1 Bloor Street West, Toronto, ON",
            "2026-07-01",
            "2027-04-30",
            "Active",
            6200000
        ),
        (
            "North York Community Centre",
            "Renovation of recreational facilities, flooring, "
            "lighting and accessibility improvements.",
            "North York, Toronto, ON",
            "2026-10-01",
            "2027-02-28",
            "Active",
            850000
        ),
        (
            "Midtown Medical Centre",
            "Interior renovation of medical offices, "
            "examination rooms and diagnostic facilities.",
            "Yonge and Eglinton, Toronto, ON",
            "2026-09-01",
            "2027-04-30",
            "Active",
            1400000
        )
    ]

    project_ids = {}
    project_dates = {}
    project_budgets = {}

    for project in projects:

        name, description, location, start, end, status, budget = project

        query.execute("""
            SELECT id FROM Project WHERE name = ?
        """, (name,))

        existing = query.fetchone()

        if existing:

            project_id = existing[0]

            query.execute("""
                UPDATE Project
                SET description = ?,
                    location = ?,
                    start_date = ?,
                    end_date = ?,
                    status = ?,
                    budget_cents = ?
                WHERE id = ?
            """, (
                description,
                location,
                start,
                end,
                status,
                cents(budget),
                project_id
            ))

        else:

            query.execute("""
                INSERT INTO Project
                (name, description, location, start_date,
                 end_date, status, budget_cents)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                name,
                description,
                location,
                start,
                end,
                status,
                cents(budget)
            ))

            project_id = query.lastrowid

        project_ids[name] = project_id
        project_dates[name] = (start, end)
        project_budgets[name] = budget


    # ==========================================
    # 3. PROJECT TEAMS
    # ==========================================

    teams = {
        "Pinnacle One Yonge": (
            "Ronald", "Mike",
            ["Ben", "William", "Alex"]
        ),

        "CIBC Square": (
            "Emily", "David",
            ["Lucas", "Ethan", "Sofia"]
        ),

        "The One": (
            "Daniel", "Jessica",
            ["Noah", "Alex", "William"]
        ),

        "North York Community Centre": (
            "Emily", "Mike",
            ["Ben", "Lucas", "Noah"]
        ),

        "Midtown Medical Centre": (
            "Daniel", "David",
            ["Ethan", "Sofia", "Alex"]
        )
    }


    # ==========================================
    # 4. PROJECT TASKS
    # ==========================================

    project_tasks = {

        "Pinnacle One Yonge": [
            (
                "Site Safety Inspection",
                "Inspect work areas, protective equipment "
                "and emergency access routes."
            ),
            (
                "Interior Framing",
                "Install metal stud framing for residential "
                "units and common areas."
            ),
            (
                "Electrical Rough-In",
                "Install conduits, junction boxes and "
                "preliminary electrical wiring."
            ),
            (
                "HVAC Installation",
                "Install ventilation ducts and mechanical "
                "equipment for residential floors."
            ),
            (
                "Plumbing Installation",
                "Install domestic water and drainage piping."
            ),
            (
                "Drywall Installation",
                "Complete drywall installation and finishing."
            ),
            (
                "Fire Protection Testing",
                "Test sprinkler systems and fire alarms."
            ),
            (
                "Final Quality Inspection",
                "Inspect completed work and record deficiencies."
            )
        ],

        "CIBC Square": [
            (
                "Site Safety Inspection",
                "Inspect office construction areas and "
                "temporary access routes."
            ),
            (
                "Office Partition Installation",
                "Install office partitions and meeting room walls."
            ),
            (
                "Electrical Wiring",
                "Install electrical distribution and office outlets."
            ),
            (
                "HVAC Installation",
                "Install and connect office ventilation systems."
            ),
            (
                "Ceiling Installation",
                "Install suspended ceilings and acoustic panels."
            ),
            (
                "Flooring Installation",
                "Install commercial carpet and tile flooring."
            ),
            (
                "Lighting Installation",
                "Install energy-efficient office lighting."
            ),
            (
                "Final Quality Inspection",
                "Inspect office fit-out before client handover."
            )
        ],

        "The One": [
            (
                "Site Safety Inspection",
                "Inspect elevated work areas and lifting equipment."
            ),
            (
                "Structural Reinforcement",
                "Install reinforcement according to structural drawings."
            ),
            (
                "Steel Connection Inspection",
                "Inspect structural connections and weld quality."
            ),
            (
                "Exterior Glazing",
                "Install exterior glazing and curtain wall panels."
            ),
            (
                "Mechanical Installation",
                "Install mechanical piping and equipment."
            ),
            (
                "Fire Protection Installation",
                "Install sprinkler piping and fire protection systems."
            ),
            (
                "Waterproofing",
                "Apply waterproofing membranes and seal joints."
            ),
            (
                "Final Quality Inspection",
                "Review completed structural and exterior work."
            )
        ],

        "North York Community Centre": [
            (
                "Site Safety Inspection",
                "Inspect renovation areas and public access barriers."
            ),
            (
                "Existing Flooring Removal",
                "Remove damaged flooring and prepare subfloor."
            ),
            (
                "Gymnasium Flooring",
                "Install sports flooring and court markings."
            ),
            (
                "Accessibility Upgrades",
                "Install accessible doors, ramps and handrails."
            ),
            (
                "Electrical Upgrades",
                "Replace lighting fixtures and electrical outlets."
            ),
            (
                "Washroom Renovation",
                "Replace plumbing fixtures and washroom finishes."
            ),
            (
                "Interior Painting",
                "Paint walls, ceilings and common areas."
            ),
            (
                "Final Quality Inspection",
                "Inspect renovated facilities before reopening."
            )
        ],

        "Midtown Medical Centre": [
            (
                "Site Safety Inspection",
                "Inspect renovation areas and infection control barriers."
            ),
            (
                "Interior Demolition",
                "Remove existing partitions and outdated fixtures."
            ),
            (
                "Examination Room Framing",
                "Install partitions for examination and treatment rooms."
            ),
            (
                "Medical Plumbing Installation",
                "Install sinks, drainage and medical water connections."
            ),
            (
                "Electrical Installation",
                "Install dedicated electrical circuits and outlets."
            ),
            (
                "Medical Ventilation Installation",
                "Install ventilation and air filtration equipment."
            ),
            (
                "Medical Equipment Installation",
                "Install examination room fixtures and equipment."
            ),
            (
                "Final Quality Inspection",
                "Inspect clinical facilities before occupancy."
            )
        ]
    }


    # start offset, deadline offset,
    # progress, status, priority

    task_details = [
        (-35, -28, 100, "Completed", "High Priority"),
        (-28, -14, 100, "Completed", "Standard"),
        (-21, -3, 75, "In Progress", "Urgent"),
        (-18, 14, 55, "In Progress", "High Priority"),
        (-10, 21, 30, "In Progress", "Standard"),
        (-7, 25, 20, "On Hold", "High Priority"),
        (7, 35, 0, "Not Started", "Standard"),
        (30, 45, 0, "Not Started", "Low Priority")
    ]

    for project_name, project_id in project_ids.items():

        manager, supervisor, workers = teams[project_name]

        project_start, project_end = project_dates[project_name]

        for j, task in enumerate(project_tasks[project_name]):

            name, description = task

            start, end, progress, status, priority = task_details[j]

            start_date = min(
                project_end,
                max(project_start, day(start))
            )

            deadline = min(
                project_end,
                max(start_date, day(end))
            )

            query.execute("""
                SELECT id FROM Task
                WHERE project_id = ? AND name = ?
            """, (project_id, name))

            existing = query.fetchone()

            if existing:

                task_id = existing[0]

                query.execute("""
                    UPDATE Task
                    SET description = ?,
                        start_date = ?,
                        deadline = ?,
                        progress = ?,
                        status = ?,
                        priority = ?
                    WHERE id = ?
                """, (
                    description,
                    start_date,
                    deadline,
                    progress,
                    status,
                    priority,
                    task_id
                ))

            else:

                query.execute("""
                    INSERT INTO Task
                    (project_id, name, description,
                     start_date, deadline, progress,
                     status, priority)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    project_id,
                    name,
                    description,
                    start_date,
                    deadline,
                    progress,
                    status,
                    priority
                ))

                task_id = query.lastrowid


            # ==========================================
            # 5. TASK ASSIGNMENTS
            # ==========================================

            assigned = [
                manager,
                supervisor,
                workers[j % len(workers)]
            ]

            if j % 3 == 0:
                assigned.append(
                    workers[(j + 1) % len(workers)]
                )

            for person in assigned:

                query.execute("""
                    SELECT 1 FROM TaskAssignment
                    WHERE task_id = ? AND account_id = ?
                """, (
                    task_id,
                    account_ids[person]
                ))

                if query.fetchone() is None:

                    query.execute("""
                        INSERT INTO TaskAssignment
                        (task_id, account_id)
                        VALUES (?, ?)
                    """, (
                        task_id,
                        account_ids[person]
                    ))


    # ==========================================
    # 6. PLANNED COSTS
    # ==========================================

    allocations = {
        "Labour": 0.35,
        "Materials": 0.40,
        "Equipment": 0.15,
        "Travel": 0.02,
        "Other": 0.08
    }

    for project_name, project_id in project_ids.items():

        budget = project_budgets[project_name]

        for category, percentage in allocations.items():

            planned_amount = cents(budget * percentage)

            query.execute("""
                INSERT OR REPLACE INTO PlannedCost
                (project_id, category, amount_cents)
                VALUES (?, ?, ?)
            """, (
                project_id,
                category,
                planned_amount
            ))


    # ==========================================
    # 7. ACTUAL EXPENSES
    # ==========================================

    spending_factors = {
        "Pinnacle One Yonge": 0.41,
        "CIBC Square": 0.72,
        "The One": 0.54,
        "North York Community Centre": 0.28,
        "Midtown Medical Centre": 0.38
    }

    # Each expense has:
    # category, description, weight, date offset
    #
    # All weights add up to 100.

    expense_templates = [
        (
            "Labour",
            "Subcontractor progress payment",
            17, -45
        ),
        (
            "Labour",
            "Monthly workforce payroll",
            13, -30
        ),
        (
            "Labour",
            "Overtime and weekend crews",
            7, -7
        ),

        (
            "Materials",
            "Primary construction materials",
            22, -55
        ),
        (
            "Materials",
            "Electrical supplies and fixtures",
            9, -35
        ),
        (
            "Materials",
            "Mechanical and finishing materials",
            8, -18
        ),

        (
            "Equipment",
            "Construction equipment rental",
            6, -40
        ),
        (
            "Equipment",
            "Temporary access equipment",
            4, -25
        ),
        (
            "Equipment",
            "Equipment maintenance",
            2, -5
        ),

        (
            "Travel",
            "Material delivery",
            1, -20
        ),
        (
            "Travel",
            "Equipment transportation",
            1, -15
        ),
        (
            "Travel",
            "Site vehicle expenses",
            1, -3
        ),

        (
            "Other",
            "Engineering consulting",
            4, -50
        ),
        (
            "Other",
            "Permits and inspections",
            3, -42
        ),
        (
            "Other",
            "Insurance and safety expenses",
            2, -10
        )
    ]

    total_weight = sum(
        expense[2] for expense in expense_templates
    )

    for project_name, project_id in project_ids.items():

        budget = project_budgets[project_name]

        project_start, project_end = project_dates[project_name]

        target_cents = cents(
            budget * spending_factors[project_name]
        )

        allocated_cents = 0

        for j, expense in enumerate(expense_templates):

            category, description, weight, offset = expense

            if j == len(expense_templates) - 1:

                amount_cents = target_cents - allocated_cents

            else:

                amount_cents = round(
                    target_cents * weight / total_weight
                )

            allocated_cents += amount_cents

            expense_date = min(
                project_end,
                max(project_start, day(offset))
            )

            query.execute("""
                SELECT id FROM ProjectExpense
                WHERE project_id = ? AND description = ?
            """, (
                project_id,
                description
            ))

            existing = query.fetchone()

            if existing:

                query.execute("""
                    UPDATE ProjectExpense
                    SET category = ?,
                        amount_cents = ?,
                        expense_date = ?
                    WHERE id = ?
                """, (
                    category,
                    amount_cents,
                    expense_date,
                    existing[0]
                ))

            else:

                query.execute("""
                    INSERT INTO ProjectExpense
                    (project_id, category, description,
                     amount_cents, expense_date)
                    VALUES (?, ?, ?, ?, ?)
                """, (
                    project_id,
                    category,
                    description,
                    amount_cents,
                    expense_date
                ))


    # ==========================================
    # 8. REQUESTS
    # ==========================================

    request_templates = [
        (
            "Additional personal protective equipment "
            "required for the construction crew.",
            -18,
            "Approved"
        ),
        (
            "Request approval for weekend overtime "
            "to maintain the construction schedule.",
            -14,
            "Approved"
        ),
        (
            "Request additional equipment rental "
            "for upcoming construction activities.",
            -10,
            "Denied"
        ),
        (
            "Request replacement of damaged tools "
            "identified during the safety inspection.",
            -6,
            "Pending"
        ),
        (
            "Request deadline extension due to "
            "delayed supplier deliveries.",
            -3,
            "Pending"
        ),
        (
            "Request additional subcontractor support "
            "to accelerate remaining work.",
            -1,
            "Pending"
        )
    ]

    for project_name, project_id in project_ids.items():

        manager, supervisor, workers = teams[project_name]

        project_start, project_end = project_dates[project_name]

        requesters = [supervisor] + workers

        for j, item in enumerate(request_templates):

            description, offset, status = item

            requester = requesters[j % len(requesters)]

            request_date = min(
                project_end,
                max(project_start, day(offset))
            )

            query.execute("""
                SELECT request_id FROM Request
                WHERE project_id = ? AND description = ?
            """, (
                project_id,
                description
            ))

            existing = query.fetchone()

            if existing:
                continue

            query.execute("""
                INSERT INTO Request
                (project_id, requester_id,
                 request_date, description, status)
                VALUES (?, ?, ?, ?, ?)
            """, (
                project_id,
                account_ids[requester],
                request_date,
                description,
                status
            ))


    # ==========================================
    # 9. SAVE DATABASE
    # ==========================================

    con.commit()

    print("\nDatabase populated successfully!")


    # ==========================================
    # 10. DISPLAY DATABASE SUMMARY
    # ==========================================

    tables = [
        "Account",
        "Project",
        "Task",
        "TaskAssignment",
        "PlannedCost",
        "ProjectExpense",
        "Request"
    ]

    print("\nDATABASE SUMMARY")
    print("-" * 50)

    for table in tables:

        query.execute(f"SELECT COUNT(*) FROM {table}")

        count = query.fetchone()[0]

        print(f"{table}: {count} records")


    # ==========================================
    # 11. DISPLAY ACCOUNT IDS
    # ==========================================

    print("\nDEMO ACCOUNTS")
    print("-" * 50)

    for firstname, lastname, role in accounts:

        print(
            f"{account_ids[firstname]} | "
            f"{firstname} {lastname} | {role}"
        )

    print("\nNew account password: Demo123")
    print("Existing account passwords are unchanged.")


    # ==========================================
    # 12. DISPLAY PROJECT FINANCES
    # ==========================================

    print("\nPROJECT FINANCES")
    print("-" * 50)

    for project_name, project_id in project_ids.items():

        budget = project_budgets[project_name]

        query.execute("""
            SELECT COALESCE(SUM(amount_cents), 0)
            FROM ProjectExpense
            WHERE project_id = ?
        """, (project_id,))

        actual = query.fetchone()[0] / 100

        remaining = budget - actual

        percentage = (actual / budget) * 100

        print(f"\n{project_name}")
        print(f"Budget: ${budget:,.2f}")
        print(f"Actual expenses: ${actual:,.2f}")
        print(f"Remaining budget: ${remaining:,.2f}")
        print(f"Budget used: {percentage:.1f}%")


except Exception as error:

    con.rollback()

    print("Database population failed:", error)

    raise

finally:

    con.close()
