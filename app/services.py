from database import get_connection
from rules import detect_category, detect_priority


class ComplaintService:

    # ----------------------------------------
    # FIND DEPARTMENT
    # ----------------------------------------

    def get_department(self, category):

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        query = """
        SELECT id, name, category, contact
        FROM departments
        WHERE category = %s
        """

        cursor.execute(query, (category,))

        department = cursor.fetchone()

        cursor.close()
        connection.close()

        return department

    # ----------------------------------------
    # FIND AUTHORIZED STAFF
    # ----------------------------------------

    def get_available_staff(self, department_id):

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        query = """
        SELECT
            id,
            name,
            email,
            role
        FROM staff
        WHERE department_id = %s
        AND is_active = TRUE
        ORDER BY id
        LIMIT 1
        """

        cursor.execute(query, (department_id,))

        staff = cursor.fetchone()

        cursor.close()
        connection.close()

        return staff

    # ----------------------------------------
    # CREATE COMPLAINT
    # ----------------------------------------

    def create_complaint(self, description, location):

        category = detect_category(description)

        priority = detect_priority(description)

        department = self.get_department(category)

        if not department:

            raise Exception(
                f"No department found for category: {category}"
            )

        department_id = department["id"]

        staff = self.get_available_staff(department_id)

        connection = get_connection()
        cursor = connection.cursor()

        # Insert complaint

        complaint_query = """
        INSERT INTO complaints
        (
            description,
            location,
            category,
            priority,
            department_id
        )
        VALUES (%s, %s, %s, %s, %s)
        """

        complaint_values = (
            description,
            location,
            category,
            priority,
            department_id
        )

        cursor.execute(
            complaint_query,
            complaint_values
        )

        complaint_id = cursor.lastrowid

        # Assign staff if available

        if staff:

            assignment_query = """
            INSERT INTO assignments
            (
                complaint_id,
                staff_id,
                status
            )
            VALUES (%s, %s, 'Active')
            """

            cursor.execute(
                assignment_query,
                (
                    complaint_id,
                    staff["id"]
                )
            )

        connection.commit()

        cursor.close()
        connection.close()

        return {
            "complaint_id": complaint_id,
            "category": category,
            "priority": priority,
            "department": department,
            "staff": staff
        }

    # ----------------------------------------
    # GET ALL COMPLAINTS
    # ----------------------------------------

    def get_all_complaints(self):

        connection = get_connection()

        cursor = connection.cursor(
            dictionary=True
        )

        query = """
        SELECT

            c.id,
            c.description,
            c.location,
            c.category,
            c.priority,
            c.status,
            c.created_at,

            d.name AS department,

            s.name AS assigned_staff,
            s.email AS staff_email,
            s.role AS staff_role

        FROM complaints c

        LEFT JOIN departments d
            ON c.department_id = d.id

        LEFT JOIN assignments a
            ON c.id = a.complaint_id
            AND a.status = 'Active'

        LEFT JOIN staff s
            ON a.staff_id = s.id

        ORDER BY c.created_at DESC
        """

        cursor.execute(query)

        complaints = cursor.fetchall()

        cursor.close()
        connection.close()

        return complaints

    # ----------------------------------------
    # GET SINGLE COMPLAINT
    # ----------------------------------------

    def get_complaint_by_id(self, complaint_id):

        connection = get_connection()

        cursor = connection.cursor(
            dictionary=True
        )

        query = """
        SELECT

            c.id,
            c.description,
            c.location,
            c.category,
            c.priority,
            c.status,
            c.created_at,

            d.name AS department,

            s.name AS assigned_staff,
            s.email AS staff_email,
            s.role AS staff_role

        FROM complaints c

        LEFT JOIN departments d
            ON c.department_id = d.id

        LEFT JOIN assignments a
            ON c.id = a.complaint_id
            AND a.status = 'Active'

        LEFT JOIN staff s
            ON a.staff_id = s.id

        WHERE c.id = %s
        """

        cursor.execute(
            query,
            (complaint_id,)
        )

        complaint = cursor.fetchone()

        cursor.close()
        connection.close()

        return complaint

    # ----------------------------------------
    # SEARCH
    # ----------------------------------------

    def search_complaints(self, keyword):

        connection = get_connection()

        cursor = connection.cursor(
            dictionary=True
        )

        query = """
        SELECT

            c.id,
            c.description,
            c.location,
            c.category,
            c.priority,
            c.status,
            c.created_at,

            d.name AS department,

            s.name AS assigned_staff,
            s.email AS staff_email

        FROM complaints c

        LEFT JOIN departments d
            ON c.department_id = d.id

        LEFT JOIN assignments a
            ON c.id = a.complaint_id
            AND a.status = 'Active'

        LEFT JOIN staff s
            ON a.staff_id = s.id

        WHERE
            c.description LIKE %s
            OR c.location LIKE %s
            OR c.category LIKE %s

        ORDER BY c.created_at DESC
        """

        search_value = f"%{keyword}%"

        cursor.execute(
            query,
            (
                search_value,
                search_value,
                search_value
            )
        )

        complaints = cursor.fetchall()

        cursor.close()
        connection.close()

        return complaints

    # ----------------------------------------
    # UPDATE STATUS
    # ----------------------------------------

    def update_status(self, complaint_id, status):

        connection = get_connection()

        cursor = connection.cursor()

        query = """
        UPDATE complaints
        SET status = %s
        WHERE id = %s
        """

        cursor.execute(
            query,
            (
                status,
                complaint_id
            )
        )

        connection.commit()

        affected_rows = cursor.rowcount

        cursor.close()
        connection.close()

        return affected_rows

    # ----------------------------------------
    # GET STAFF COMPLAINTS
    # ----------------------------------------

    def get_staff_complaints(self, staff_id):

        connection = get_connection()

        cursor = connection.cursor(
            dictionary=True
        )

        query = """
        SELECT

            c.id,
            c.description,
            c.location,
            c.category,
            c.priority,
            c.status,
            c.created_at,

            d.name AS department

        FROM complaints c

        JOIN assignments a
            ON c.id = a.complaint_id

        JOIN departments d
            ON c.department_id = d.id

        WHERE a.staff_id = %s
        AND a.status = 'Active'

        ORDER BY c.created_at DESC
        """

        cursor.execute(
            query,
            (staff_id,)
        )

        complaints = cursor.fetchall()

        cursor.close()
        connection.close()

        return complaints

    # ----------------------------------------
    # GET STAFF
    # ----------------------------------------

    def get_staff(self):

        connection = get_connection()

        cursor = connection.cursor(
            dictionary=True
        )

        query = """
        SELECT

            s.id,
            s.name,
            s.email,
            s.role,
            s.is_active,

            d.name AS department

        FROM staff s

        JOIN departments d
            ON s.department_id = d.id

        ORDER BY s.id
        """

        cursor.execute(query)

        staff = cursor.fetchall()

        cursor.close()
        connection.close()

        return staff