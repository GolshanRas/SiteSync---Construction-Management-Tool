import sqlite3
import os

db_path = os.path.join(os.path.dirname(__file__), "UserData.db")

con = sqlite3.connect(db_path)
con.execute("PRAGMA foreign_keys = ON")

try:
    cursor = con.cursor()

    cursor.execute("""
        INSERT OR IGNORE INTO ProjectMember (project_id, account_id)
        SELECT DISTINCT t.project_id, ta.account_id
        FROM TaskAssignment ta
        JOIN Task t ON ta.task_id = t.id
    """)

    added = cursor.rowcount
    con.commit()

    print(f"Successfully added {added} project memberships.")

except Exception as error:
    con.rollback()
    print("Error:", error)

finally:
    con.close()