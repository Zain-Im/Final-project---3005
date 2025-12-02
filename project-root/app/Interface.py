import psycopg2

# Database Connection Function
def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="Health and Fitness Club Database",
        user="postgres",
        password="postgres",
        port="5432"
    )

# Member Registration Function
def sign_up_member():
    print("\n=== Member Registration ===")
    fname = input("First name: ").strip()
    lname = input("Last name: ").strip()
    phone = input("Phone ((XXX) XXX-XXXX): ").strip()
    email = input("Email: ").strip()
    gender = input("Gender: ").strip()
    dob = input("Date of birth (YYYY-MM-DD): ").strip()
    conn = get_connection()
    cur = conn.cursor()
    try:
        insert_query = """
            INSERT INTO Member (fname, lname, phone, email, gender, date_of_birth)
            VALUES (%s, %s, %s, %s, %s, %s)
            RETURNING member_id;
        """

        cur.execute(insert_query, (
            fname,
            lname,
            phone if phone else None,
            email,
            gender if gender else None,
            dob if dob else None
        ))
        conn.commit()

        print(f"\n Member registered successfully!\n")

    except psycopg2.Error as e:
        print("\n Error while registering new member.")
        print("Details:", e)
        if "unique" in str(e).lower():
            print("Email already exists. Use a different email.\n")
    finally:
        cur.close()
        conn.close()

#Profile Management Logic
def profile_management(member_id):
    while True:
        print("\n=== Profile Management ===")
        print("1. Update Personal Details")
        print("2. Fitness Goals")
        print("3. Input New Health Metric")
        print("0. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            update_personal_details(member_id)
        elif choice == "2":
            fitness_goal_menu(member_id)
        elif choice == "3":
            add_health_metric(member_id)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")

#Profile management option 1            
def update_personal_details(member_id):
    fields = {
        "1": ("fname", "First Name"),
        "2": ("lname", "Last Name"),
        "3": ("phone", "Phone Number"),
        "4": ("email", "Email"),
        "5": ("gender", "Gender"),
        "6": ("date_of_birth", "Date of Birth (YYYY-MM-DD)")
    }

    print("\n=== Update Personal Details ===")
    for key, (_, label) in fields.items():
        print(f"{key}. {label}")

    choice = input("Select field to update: ")

    if choice not in fields:
        print("Invalid choice.")
        return

    column, label = fields[choice]
    new_value = input(f"Enter new {label}: ")
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute(f"UPDATE Member SET {column} = %s WHERE member_id = %s", (new_value, member_id))
        conn.commit()

        print("Personal detail updated successfully!")
    except psycopg2.Error as e:
        print("\n Error while updating field.")
        print("Details:", e)
        print("Personal detail update failed!")
    finally:
        cur.close()
        conn.close()

#Profile Management option 2
def fitness_goal_menu(member_id):
    while True:
        print("\n=== Fitness Goals ===")
        print("1. View Fitness Goals")
        print("2. Add Fitness Goal")
        print("0. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            view_fitness_goals(member_id)
        elif choice == "2":
            add_fitness_goal(member_id)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
#Profile Management Option 3
def add_health_metric(member_id):
    date = input("Enter date (YYYY-MM-DD): ")
    time = input("Enter time (HH:MM): ")
    heart = input("Heart Rate(bpm): ")
    height = input("Height(cm): ")
    weight = input("Weight(lbs): ")
    try:
        heart = int(heart) if heart else None
        height = float(height) if height else None
        weight = float(weight) if weight else None
    except ValueError:
        print("Invalid numeric input. Please enter valid numbers for heart rate, height, and weight.")
        return
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("""
            INSERT INTO HealthMetric (member_id, date, time, heart_rate, height, weight)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (member_id, date, time, heart, height, weight))

        conn.commit()
        print("Health metric added successfully!")
    except psycopg2.Error as e:
        print("\n Error while registering updating field.")
        print("Details:", e)
        print("Health metric insert failed!")
    finally:
        cur.close()
        conn.close()

#Fitness goal option 1
def view_fitness_goals(member_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT goal_number, goal_type, target_value
        FROM FitnessGoal WHERE member_id = %s
        ORDER BY goal_number;
    """, (member_id,))

    rows = cur.fetchall()
    cur.close()
    conn.close()

    print("\n=== Your Fitness Goals ===")
    if not rows:
        print("No fitness goals found.")
        return

    for g in rows:
        print(f"- Goal #{g[0]} - {g[1]}: target value: {g[2]}")

#Fitness goal option 2
def add_fitness_goal(member_id):
    while True:
        print("\nEnter Goal Type")
        print("1. Weight(lbs)")
        print("2. Running Distance(km)")
        print("3. Body fat(%)")
        print("0. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            goal_type = "Weight(lbs)"
            break
        elif choice == "2":
            goal_type = "Running Distance(km)"
            break
        elif choice == "3":
            goal_type = "Body fat(%)"
            break
        elif choice == "0":
            return
        else:
            print("Invalid choice.")
    target = input("Enter target value: ")

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO FitnessGoal (member_id, goal_number, goal_type, target_value)
        VALUES (%s, NULL, %s, %s)
    """, (member_id, goal_type, target))

    conn.commit()
    cur.close()
    conn.close()

    print("Fitness goal added successfully!")
#Health History Logic
def view_health_history(member_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT date, time, heart_rate, height, weight
        FROM HealthMetric
        WHERE member_id = %s
        ORDER BY date DESC, time DESC;
    """, (member_id,))

    rows = cur.fetchall()
    cur.close()
    conn.close()

    print("\n=== Health History ===")
    if not rows:
        print("No health entries found.")
        return

    # Pretty print each entry; handle NULLs gracefully
    for r in rows:
        date_str = r[0].isoformat() if r[0] is not None else "NULL"
        time_str = (r[1].strftime("%H:%M:%S") if r[1] is not None else "NULL")
        heart = str(r[2]) if r[2] is not None else "N/A"
        height = (f"{r[3]:.2f}" if r[3] is not None else "N/A")
        weight = (f"{r[4]:.2f}" if r[4] is not None else "N/A")

        print(f"[{date_str} {time_str}] HeartRate: {heart}  Height: {height}  Weight: {weight}")
#DashBoard Logic
def dashboard(member_id):
    conn = get_connection()
    cur = conn.cursor()

    # Get latest health metric
    cur.execute("""
        SELECT date, time, heart_rate, height, weight
        FROM HealthMetric
        WHERE member_id = %s
        ORDER BY date DESC, time DESC
        LIMIT 1;
    """, (member_id,))
    latest_metric = cur.fetchone()

    # Get all fitness goals
    cur.execute("""
        SELECT goal_number, goal_type, target_value
        FROM FitnessGoal
        WHERE member_id = %s
        ORDER BY goal_number ASC;
    """, (member_id,))
    goals = cur.fetchall()

    cur.close()
    conn.close()

    # DISPLAY DASHBOARD
    print("\n=== Member Dashboard ===")

    # Latest metric
    print("\n-- Latest Health Metric --")
    if latest_metric is None:
        print("No health metrics recorded.")
    else:
        date, time, heartrate, height, weight = latest_metric
        print(f"Date:        {date.isoformat()}")
        print(f"Time:        {time.strftime('%H:%M:%S')}")
        print(f"Heart Rate:  {heartrate if heartrate is not None else 'N/A'}")
        print(f"Height:      {f'{height:.2f}' if height is not None else 'N/A'}")
        print(f"Weight:      {f'{weight:.2f}' if weight is not None else 'N/A'}")

    # Goals
    print("\n-- Active Fitness Goals --")
    if not goals:
        print("No goals found.")
    else:
        for goal in goals:
            goal_number, goal_type, target_value = goal
            print(f"Goal #{goal_number} - Goal Type:{goal_type} - Target: {target_value}")
#Set Availibility logic
def set_availability(trainer_id):
    print("\n=== Set Availability ===")

    date = input("Enter date (YYYY-MM-DD): ")
    start_time = input("Start time (HH:MM): ")
    end_time = input("End time (HH:MM): ")

    # Basic validation
    if end_time <= start_time:
        print("End time must be AFTER start time.")
        return

    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute("""
            INSERT INTO TrainerAvailability (date, start_time, end_time, trainer_id)
            VALUES (%s, %s, %s, %s);
        """, (date, start_time, end_time, trainer_id))

        conn.commit()
        print("Availability added successfully!")

    except psycopg2.Error as e:
        print("\n Error while registering updating field.")
        print("Details:", e)
        print("Availibility insert failed!")

    finally:
        cur.close()
        conn.close()
#Member lookup logic
def member_lookup():
    print("\n=== Member Lookup ===")
    fname = input("Enter member's first name: ").strip()
    lname = input("Enter member's last name: ").strip()

    # Build search patterns for LIKE
    fname_pattern = f"%{fname}%" if fname else None
    lname_pattern = f"%{lname}%" if lname else None

    conn = get_connection()
    cur = conn.cursor()
    
    query = """
        SELECT fname, lname, last_metric_date, last_metric_time, heart_rate, height, weight,
               goal_number, goal_type, target_value
        FROM MemberLookupView
        WHERE LOWER(fname) LIKE LOWER(%s)
          AND LOWER(lname) LIKE LOWER(%s)
        ORDER BY fname;
    """

    cur.execute(query, (fname_pattern, lname_pattern))
    rows = cur.fetchall()

    cur.close()
    conn.close()

    if not rows:
        print("No members found matching that name.\n")
        return

    print("\n=== Lookup Results ===")
    for row in rows:
        fname, lname, metric_date, metric_time, heart, height, weight, goal_num, goal_type, target = row
        print(f"\nMember: {fname}" + " " + f"{lname}")
        if metric_date:
            print(f"  Last Health Metric: {metric_date} {metric_time}")
            print(f"    Heart Rate: {heart}")
            print(f"    Height: {height}")
            print(f"    Weight: {weight}")
        else:
            print("  No health metrics recorded.")

        if goal_num:
            print(f"  Latest Fitness Goal: #{goal_num} - {goal_type} - target: {target}")
        else:
            print("  No fitness goals recorded.")
#Equipment Maintenence menu
def equipment_maintenance_menu():
    while True:
        print("\n=== Equipment Maintenance ===")
        print("1. Log Issue")
        print("2. Track Repair Status")
        print("0. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            add_equipment_issue()
        elif choice == "2":
            track_repair_status()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
#Add equipment issue logic
def add_equipment_issue():
    print("\n=== Add Equipment Issue ===")
    name = input("Enter equipment name: ").strip()

    conn = get_connection()
    cur = conn.cursor()

    # Get equipment_id from name
    cur.execute("""
        SELECT equipment_id FROM Equipment
        WHERE LOWER(name) = LOWER(%s);
    """, (name,))

    result = cur.fetchone()

    if not result:
        print("No equipment found with that name.")
        cur.close()
        conn.close()
        return

    equipment_id = result[0]

    issue_desc = input("Describe the issue: ").strip()
    status = input("Operational status (Operational / Not-operational): ").strip()
    date = input("Enter date (YYYY-MM-DD): ")
    time = input("Enter time (HH:MM): ")
    # Insert the issue
    cur.execute("""
        INSERT INTO EquipmentIssue (description, operational_status, date, time, equipment_id)
        VALUES (%s, %s, %s, %s, %s);
    """, (issue_desc, status, date, time, equipment_id))

    conn.commit()

    cur.close()
    conn.close()

    print("Issue successfully logged.")

#Track repair status logic
def track_repair_status():
    print("\n=== Track Repair Status ===")
    equipment_name = input("Enter equipment name: ").strip()

    conn = get_connection()
    cur = conn.cursor()

    # Get equipment_id from name
    cur.execute("""
        SELECT equipment_id FROM Equipment
        WHERE LOWER(name) = LOWER(%s);
    """, (equipment_name,))
    result = cur.fetchone()

    if not result:
        print("No equipment found with that name.")
        cur.close()
        conn.close()
        return

    equipment_id = result[0]

    # Fetch all issues for that equipment
    cur.execute("""
        SELECT operational_status
        FROM EquipmentIssue
        WHERE equipment_id = %s;
    """, (equipment_id,))

    issues = cur.fetchall()

    cur.close()
    conn.close()

    if not issues:
        print("No issues recorded. Equipment is operational.")
        return

    # Determine overall status
    needs_repair = False
    for status in issues:
        if status[0].lower() == "not-operational":
            needs_repair = True
            break

    print("\n=== Equipment Status ===")
    if needs_repair:
        print("Status: Needs Repair")
    else:
        print("Status: Operational")
#Bills and payment menu
def bills_and_payment_menu():
    while True:
        print("\n=== Bills and Payment ===")
        print("1. Generate Bill")
        print("2. Record Payment")
        print("3. View Bill Status")
        print("0. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            generate_bill()
        elif choice == "2":
            record_payment()
        elif choice == "3":
            view_bill_status()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
#Generate bill logic
def generate_bill():
    try:
        conn = get_connection()
        cur = conn.cursor()

        email = input("Enter the member's email: ").strip()

        # Fetch member_id
        cur.execute("SELECT member_id FROM Member WHERE email = %s", (email,))
        result = cur.fetchone()
        if not result:
            print("No member found with that email.")
            return
        member_id = result[0]
        # Admin chooses membership fee amount or use default
        fee = input("Enter membership fee (default 50.00): ").strip()
        if fee == "":
            fee = 50.00
        else:
            fee = float(fee)

        cur.execute("""
            INSERT INTO Bills (total, member_id)
            VALUES (%s, %s)
            RETURNING bill_id
        """, (fee, member_id))
        conn.commit()

        print(f"Bill generated successfully!")

    except Exception as e:
        print("Error generating bill:", e)
        conn.rollback()
    finally:
        cur.close()
        conn.close()
#record payment logic
def record_payment():
    try:
        conn = get_connection()
        cur = conn.cursor()

        bill_id = input("Enter bill ID: ").strip()
        amount = float(input("Enter payment amount: ").strip())
        date = input("Enter date (YYYY-MM-DD): ")

        cur.execute("""
            INSERT INTO Payments (date, amount_paid, bill_id)
            VALUES (%s, %s, %s)
        """, (date, amount, bill_id))

        conn.commit()
        print("Payment recorded successfully!")

    except Exception as e:
        print("Error recording payment:", e)
        conn.rollback()
    finally:
        cur.close()
        conn.close()
#view bill status logic
def view_bill_status():
    try:
        conn = get_connection()
        cur = conn.cursor()

        bill_id = input("Enter bill ID: ").strip()

        cur.execute("""
            SELECT b.bill_id,
                   b.total,
                   COALESCE(SUM(p.amount_paid), 0) AS paid,
                   (b.total - COALESCE(SUM(p.amount_paid), 0)) AS amount_due
            FROM Bills b
            LEFT JOIN Payments p ON b.bill_id = p.bill_id
            WHERE b.bill_id = %s
            GROUP BY b.bill_id, b.total
        """, (bill_id,))

        row = cur.fetchone()

        if not row:
            print("Bill not found.")
            return

        bill_id, total, paid, due = row
        if due <=0:
            status = "Paid"
        elif due >= total:
            status = "Unpaid"
        else:
            status = "Paritally paid"

        print("\n--- Bill Status ---")
        print(f"Bill ID: {bill_id}")
        print(f"Total: {total}")
        print(f"Paid: {paid}")
        print(f"Amount Due: {due}")
        print(f"Status: {status}")

    except Exception as e:
        print("Error viewing bill status:", e)
    finally:
        cur.close()
        conn.close()

def get_first_member():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT member_id, fname, lname FROM Member ORDER BY member_id LIMIT 1;")
    row = cur.fetchone()
    cur.close()
    conn.close()

    if not row:
        print("No members found. Please sign up first.")
        return None

    member_id = row[0]
    print(f"\nLogged in as: {row[1]} {row[2]}")
    return member_id

def get_first_trainer():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT trainer_id, fname, lname FROM Trainer ORDER BY trainer_id LIMIT 1;")
    row = cur.fetchone()
    cur.close()
    conn.close()

    if not row:
        print("No trainers found.")
        return None

    trainer_id = row[0]
    print(f"\nLogged in as Trainer: {row[1]} {row[2]}")
    return trainer_id

def get_first_admin():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT admin_id, fname, lname FROM Admin ORDER BY admin_id LIMIT 1;")
    row = cur.fetchone()
    cur.close()
    conn.close()

    if not row:
        print("No admins found.")
        return None

    admin_id = row[0]
    print(f"\nLogged in as Admin: {row[1]} {row[2]}")
    return admin_id

def member_portal():
    member_id = get_first_member()
    if not member_id:
        return

    while True:
        print("\n=== Member Menu ===")
        print("1. Profile Management")
        print("2. View Health History")
        print("3. Dashboard") 
        print("0. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            profile_management(member_id)
        elif choice == "2":
            view_health_history(member_id)
        elif choice == "3":
            dashboard(member_id)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")

def trainer_portal():
    trainer_id = get_first_trainer()
    if not trainer_id:
        return

    while True:
        print("\n=== Trainer Menu ===")
        print("1. Set Availability")
        print("2. Member Lookup")
        print("0. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            set_availability(trainer_id)
        elif choice == "2":
            member_lookup()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")

def admin_portal():
    admin_id = get_first_admin()
    if not admin_id:
        return
    
    while True:
        print("\n=== Admin Menu ===")
        print("1. Equipment Maintenance")
        print("2. Bills and Payment")
        print("0. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            equipment_maintenance_menu()
        if choice == "2":
            bills_and_payment_menu()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


# Main Menu
def main():
    while True:
        print("===================================")
        print(" Health & Fitness Club Prototype ")
        print("===================================")
        print("1. Sign up as a Member")
        print("2. Login as Member")
        print("3. Login as Trainer")
        print("4. Login as Admin")
        print("5. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            sign_up_member()
        elif choice == "2":
            member_portal()
        elif choice == "3":
            trainer_portal()
        elif choice == "4":
            admin_portal()
        elif choice == "5":
            print("\nExiting system...")
            break
        else:
            print("\nInvalid option. Try again.\n")


if __name__ == "__main__":
    main()