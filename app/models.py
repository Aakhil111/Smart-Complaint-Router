class Complaint:

    def __init__(
        self,
        description,
        location,
        category=None,
        priority=None,
        department_id=None,
        status="Submitted"
    ):

        self.description = description
        self.location = location
        self.category = category
        self.priority = priority
        self.department_id = department_id
        self.status = status