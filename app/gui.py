import tkinter as tk

from tkinter import ttk, messagebox

from services import ComplaintService


class ComplaintRouterApp:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Smart Complaint Router"
        )

        self.root.geometry(
            "1100x700"
        )

        self.root.minsize(
            900,
            600
        )

        self.service = ComplaintService()

        self.setup_style()

        self.create_interface()

    # ==========================================
    # STYLE
    # ==========================================

    def setup_style(self):

        style = ttk.Style()

        try:
            style.theme_use("clam")
        except:
            pass

        style.configure(
            "Title.TLabel",
            font=("Arial", 24, "bold")
        )

        style.configure(
            "Heading.TLabel",
            font=("Arial", 15, "bold")
        )

        style.configure(
            "TButton",
            font=("Arial", 11),
            padding=8
        )

        style.configure(
            "Treeview",
            rowheight=30,
            font=("Arial", 10)
        )

        style.configure(
            "Treeview.Heading",
            font=("Arial", 10, "bold")
        )

    # ==========================================
    # MAIN INTERFACE
    # ==========================================

    def create_interface(self):

        title = ttk.Label(
            self.root,
            text="SMART COMPLAINT ROUTER",
            style="Title.TLabel"
        )

        title.pack(
            pady=20
        )

        subtitle = ttk.Label(
            self.root,
            text=(
                "Automatic complaint classification, "
                "department routing and authorized staff assignment"
            )
        )

        subtitle.pack(
            pady=(0, 15)
        )

        notebook = ttk.Notebook(
            self.root
        )

        notebook.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        self.submit_tab = ttk.Frame(
            notebook
        )

        self.complaints_tab = ttk.Frame(
            notebook
        )

        self.search_tab = ttk.Frame(
            notebook
        )

        self.staff_tab = ttk.Frame(
            notebook
        )

        notebook.add(
            self.submit_tab,
            text="Submit Complaint"
        )

        notebook.add(
            self.complaints_tab,
            text="All Complaints"
        )

        notebook.add(
            self.search_tab,
            text="Search"
        )

        notebook.add(
            self.staff_tab,
            text="Staff Dashboard"
        )

        self.create_submit_tab()

        self.create_complaints_tab()

        self.create_search_tab()

        self.create_staff_tab()

    # ==========================================
    # SUBMIT TAB
    # ==========================================

    def create_submit_tab(self):

        frame = ttk.Frame(
            self.submit_tab,
            padding=30
        )

        frame.pack(
            fill="both",
            expand=True
        )

        ttk.Label(
            frame,
            text="Submit New Complaint",
            style="Heading.TLabel"
        ).pack(
            pady=(0, 20)
        )

        ttk.Label(
            frame,
            text="Complaint Description"
        ).pack(
            anchor="w"
        )

        self.description_text = tk.Text(
            frame,
            height=8,
            font=("Arial", 11)
        )

        self.description_text.pack(
            fill="x",
            pady=8
        )

        ttk.Label(
            frame,
            text="Location"
        ).pack(
            anchor="w",
            pady=(10, 0)
        )

        self.location_entry = ttk.Entry(
            frame,
            font=("Arial", 11)
        )

        self.location_entry.pack(
            fill="x",
            pady=8
        )

        submit_button = ttk.Button(
            frame,
            text="Submit Complaint",
            command=self.submit_complaint
        )

        submit_button.pack(
            pady=20
        )

        self.result_label = ttk.Label(
            frame,
            text="",
            justify="left"
        )

        self.result_label.pack(
            pady=10
        )

    # ==========================================
    # SUBMIT COMPLAINT
    # ==========================================

    def submit_complaint(self):

        description = (
            self.description_text
            .get("1.0", tk.END)
            .strip()
        )

        location = (
            self.location_entry
            .get()
            .strip()
        )

        if not description:

            messagebox.showwarning(
                "Missing Information",
                "Please enter the complaint."
            )

            return

        if not location:

            messagebox.showwarning(
                "Missing Information",
                "Please enter the location."
            )

            return

        try:

            result = (
                self.service.create_complaint(
                    description,
                    location
                )
            )

            staff = result["staff"]

            if staff:

                staff_text = (
                    f"{staff['name']}\n"
                    f"{staff['email']}\n"
                    f"{staff['role']}"
                )

            else:

                staff_text = (
                    "No active authorized staff "
                    "available."
                )

            department = result["department"]

            message = (
                f"Complaint submitted successfully!\n\n"
                f"Complaint ID: "
                f"{result['complaint_id']}\n\n"
                f"Category: "
                f"{result['category']}\n\n"
                f"Priority: "
                f"{result['priority']}\n\n"
                f"Department: "
                f"{department['name']}\n\n"
                f"Assigned Officer:\n"
                f"{staff_text}"
            )

            messagebox.showinfo(
                "Complaint Submitted",
                message
            )

            self.description_text.delete(
                "1.0",
                tk.END
            )

            self.location_entry.delete(
                0,
                tk.END
            )

            self.refresh_complaints()

        except Exception as error:

            messagebox.showerror(
                "Database Error",
                str(error)
            )

    # ==========================================
    # ALL COMPLAINTS TAB
    # ==========================================

    def create_complaints_tab(self):

        top_frame = ttk.Frame(
            self.complaints_tab
        )

        top_frame.pack(
            fill="x",
            padx=10,
            pady=10
        )

        ttk.Button(
            top_frame,
            text="Refresh",
            command=self.refresh_complaints
        ).pack(
            side="right"
        )

        columns = (
            "id",
            "category",
            "priority",
            "department",
            "staff",
            "status",
            "location"
        )

        self.complaints_tree = ttk.Treeview(
            self.complaints_tab,
            columns=columns,
            show="headings"
        )

        headings = {
            "id": "ID",
            "category": "Category",
            "priority": "Priority",
            "department": "Department",
            "staff": "Assigned Staff",
            "status": "Status",
            "location": "Location"
        }

        for column in columns:

            self.complaints_tree.heading(
                column,
                text=headings[column]
            )

            self.complaints_tree.column(
                column,
                width=130
            )

        self.complaints_tree.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        self.complaints_tree.bind(
            "<Double-1>",
            self.show_selected_complaint
        )

        self.refresh_complaints()

    # ==========================================
    # REFRESH COMPLAINTS
    # ==========================================

    def refresh_complaints(self):

        if not hasattr(
            self,
            "complaints_tree"
        ):
            return

        for item in self.complaints_tree.get_children():

            self.complaints_tree.delete(
                item
            )

        try:

            complaints = (
                self.service
                .get_all_complaints()
            )

            for complaint in complaints:

                self.complaints_tree.insert(
                    "",
                    "end",
                    values=(
                        complaint["id"],
                        complaint["category"],
                        complaint["priority"],
                        complaint["department"] or "-",
                        complaint["assigned_staff"] or "Unassigned",
                        complaint["status"],
                        complaint["location"]
                    )
                )

        except Exception as error:

            messagebox.showerror(
                "Error",
                str(error)
            )

    # ==========================================
    # SHOW COMPLAINT
    # ==========================================

    def show_selected_complaint(
        self,
        event=None
    ):

        selected = (
            self.complaints_tree
            .selection()
        )

        if not selected:

            return

        values = (
            self.complaints_tree
            .item(selected[0])
            ["values"]
        )

        complaint_id = values[0]

        self.show_complaint(
            complaint_id
        )

    # ==========================================
    # COMPLAINT DETAILS
    # ==========================================

    def show_complaint(
        self,
        complaint_id
    ):

        complaint = (
            self.service
            .get_complaint_by_id(
                complaint_id
            )
        )

        if not complaint:

            messagebox.showerror(
                "Error",
                "Complaint not found."
            )

            return

        window = tk.Toplevel(
            self.root
        )

        window.title(
            f"Complaint #{complaint_id}"
        )

        window.geometry(
            "600x600"
        )

        frame = ttk.Frame(
            window,
            padding=25
        )

        frame.pack(
            fill="both",
            expand=True
        )

        information = (
            f"Complaint ID: {complaint['id']}\n\n"
            f"Description:\n"
            f"{complaint['description']}\n\n"
            f"Location: {complaint['location']}\n\n"
            f"Category: {complaint['category']}\n\n"
            f"Priority: {complaint['priority']}\n\n"
            f"Department: {complaint['department']}\n\n"
            f"Assigned Staff: "
            f"{complaint['assigned_staff'] or 'Unassigned'}\n\n"
            f"Staff Email: "
            f"{complaint['staff_email'] or '-'}\n\n"
            f"Staff Role: "
            f"{complaint['staff_role'] or '-'}\n\n"
            f"Status: {complaint['status']}\n\n"
            f"Created: {complaint['created_at']}"
        )

        ttk.Label(
            frame,
            text=information,
            justify="left",
            wraplength=520
        ).pack(
            anchor="w"
        )

        ttk.Label(
            frame,
            text="Update Status",
            style="Heading.TLabel"
        ).pack(
            pady=(25, 10)
        )

        status_var = tk.StringVar(
            value=complaint["status"]
        )

        status_box = ttk.Combobox(
            frame,
            textvariable=status_var,
            values=[
                "Submitted",
                "In Progress",
                "Resolved",
                "Rejected",
                "Closed"
            ],
            state="readonly"
        )

        status_box.pack(
            fill="x"
        )

        def update_status():

            new_status = status_var.get()

            try:

                self.service.update_status(
                    complaint_id,
                    new_status
                )

                messagebox.showinfo(
                    "Updated",
                    "Complaint status updated."
                )

                window.destroy()

                self.refresh_complaints()

            except Exception as error:

                messagebox.showerror(
                    "Error",
                    str(error)
                )

        ttk.Button(
            frame,
            text="Update Status",
            command=update_status
        ).pack(
            pady=15
        )

    # ==========================================
    # SEARCH TAB
    # ==========================================

    def create_search_tab(self):

        top = ttk.Frame(
            self.search_tab,
            padding=15
        )

        top.pack(
            fill="x"
        )

        self.search_entry = ttk.Entry(
            top,
            font=("Arial", 11)
        )

        self.search_entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 10)
        )

        ttk.Button(
            top,
            text="Search",
            command=self.search_complaints
        ).pack(
            side="right"
        )

        columns = (
            "id",
            "category",
            "priority",
            "staff",
            "status",
            "location"
        )

        self.search_tree = ttk.Treeview(
            self.search_tab,
            columns=columns,
            show="headings"
        )

        headings = {
            "id": "ID",
            "category": "Category",
            "priority": "Priority",
            "staff": "Assigned Staff",
            "status": "Status",
            "location": "Location"
        }

        for column in columns:

            self.search_tree.heading(
                column,
                text=headings[column]
            )

        self.search_tree.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

    # ==========================================
    # SEARCH
    # ==========================================

    def search_complaints(self):

        keyword = (
            self.search_entry
            .get()
            .strip()
        )

        if not keyword:

            messagebox.showwarning(
                "Search",
                "Enter a search keyword."
            )

            return

        try:

            complaints = (
                self.service
                .search_complaints(
                    keyword
                )
            )

            for item in self.search_tree.get_children():

                self.search_tree.delete(
                    item
                )

            for complaint in complaints:

                self.search_tree.insert(
                    "",
                    "end",
                    values=(
                        complaint["id"],
                        complaint["category"],
                        complaint["priority"],
                        complaint["assigned_staff"] or "Unassigned",
                        complaint["status"],
                        complaint["location"]
                    )
                )

        except Exception as error:

            messagebox.showerror(
                "Search Error",
                str(error)
            )

    # ==========================================
    # STAFF DASHBOARD
    # ==========================================

    def create_staff_tab(self):

        frame = ttk.Frame(
            self.staff_tab,
            padding=15
        )

        frame.pack(
            fill="both",
            expand=True
        )

        ttk.Label(
            frame,
            text="Authorized Staff",
            style="Heading.TLabel"
        ).pack(
            anchor="w",
            pady=(0, 10)
        )

        columns = (
            "id",
            "name",
            "email",
            "role",
            "department",
            "active"
        )

        self.staff_tree = ttk.Treeview(
            frame,
            columns=columns,
            show="headings"
        )

        headings = {
            "id": "ID",
            "name": "Name",
            "email": "Email",
            "role": "Role",
            "department": "Department",
            "active": "Active"
        }

        for column in columns:

            self.staff_tree.heading(
                column,
                text=headings[column]
            )

            self.staff_tree.column(
                column,
                width=150
            )

        self.staff_tree.pack(
            fill="both",
            expand=True
        )

        ttk.Button(
            frame,
            text="Refresh Staff",
            command=self.refresh_staff
        ).pack(
            pady=10
        )

        self.refresh_staff()

    # ==========================================
    # REFRESH STAFF
    # ==========================================

    def refresh_staff(self):

        for item in self.staff_tree.get_children():

            self.staff_tree.delete(
                item
            )

        try:

            staff = (
                self.service
                .get_staff()
            )

            for person in staff:

                self.staff_tree.insert(
                    "",
                    "end",
                    values=(
                        person["id"],
                        person["name"],
                        person["email"],
                        person["role"],
                        person["department"],
                        "Yes"
                        if person["is_active"]
                        else "No"
                    )
                )

        except Exception as error:

            messagebox.showerror(
                "Error",
                str(error)
            )


def run_app():

    root = tk.Tk()

    app = ComplaintRouterApp(
        root
    )

    root.mainloop()