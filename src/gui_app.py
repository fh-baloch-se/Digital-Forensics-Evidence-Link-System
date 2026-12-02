import customtkinter as ctk
import oracledb as myConn
from tkinter import messagebox

# ==========================================
# 1. ORACLE DB CONNECTION
# ==========================================
# ---------- DATABASE SETTINGS (change these to your own) ----------
DB_USER = "YOUR_USER"
DB_PASSWORD = "YOUR_PASSWORD"
DB_DSN = "localhost:1521/xe"
# -----------------------------------------------------------------
def get_connection():
    try:
        return myConn.connect(user=DB_USER, password=DB_PASSWORD, dsn=DB_DSN)
    except Exception as e:
        messagebox.showerror("Database Connection Error", str(e))
        return None


# ==========================================
# 2. MAIN APP CLASS
# ==========================================
class DFEL_System(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Digital Forensics & Evidence Link System")
        self.geometry("1200x750")
        ctk.set_appearance_mode("Dark")

        # --- Sidebar ---
        self.sidebar = ctk.CTkFrame(self, width=250, corner_radius=0, fg_color="#185FA5")
        self.sidebar.pack(side="left", fill="y")

        ctk.CTkLabel(self.sidebar, text="FH Project MENU", font=("Arial", 24, "bold"), text_color="white").pack(pady=30)

        btn_style = {"fg_color": "#0C447C", "text_color": "white", "hover_color": "#08305A", "width": 200, "height": 40}

        ctk.CTkButton(self.sidebar, text="1. Show All Cases", command=self.show_all_cases, **btn_style).pack(pady=10)
        ctk.CTkButton(self.sidebar, text="2. Full Report", command=self.full_report, **btn_style).pack(pady=10)
        ctk.CTkButton(self.sidebar, text="3. Smart Search", command=self.smart_search_ui, **btn_style).pack(pady=10)
        ctk.CTkButton(self.sidebar, text="4. Add Crime Scene", command=self.add_crime_ui, **btn_style).pack(pady=10)
        ctk.CTkButton(self.sidebar, text="5. Add Suspects/Evidence", command=self.add_sei_ui, **btn_style).pack(pady=10)
        ctk.CTkButton(self.sidebar, text="6. Update Status", command=self.update_status_ui, **btn_style).pack(pady=10)
        ctk.CTkButton(self.sidebar, text="7. Delete Case", command=self.delete_case_ui, **btn_style).pack(pady=10)
        ctk.CTkButton(self.sidebar, text="8. Case Summary", command=self.case_summary, **btn_style).pack(pady=10)

        ctk.CTkButton(self.sidebar, text="Exit System", command=self.quit, fg_color="#A32D2D", hover_color="#7A1A1A",
                      width=200, height=40).pack(side="bottom", pady=30)

        # --- Main Content Area ---
        self.main_frame = ctk.CTkFrame(self, corner_radius=10, fg_color="#F3F4F6")
        self.main_frame.pack(side="right", fill="both", expand=True, padx=20, pady=20)

        self.title_lbl = ctk.CTkLabel(self.main_frame, text="Welcome to Investigation Dashboard",
                                      font=("Arial", 22, "bold"), text_color="#185FA5")
        self.title_lbl.pack(pady=10)

        self.output_box = ctk.CTkTextbox(self.main_frame, width=850, height=500, font=("Consolas", 14), border_width=1)
        self.output_box.pack(pady=10, fill="both", expand=True)
        self.output_box.configure(state="disabled")

    def write_output(self, text, clear=False):
        self.output_box.configure(state="normal")
        if clear:
            self.output_box.delete("0.0", "end")
        self.output_box.insert("end", text)
        self.output_box.configure(state="disabled")

    def clear_view(self, title):
        self.title_lbl.configure(text=title)
        self.write_output("", clear=True)
        if hasattr(self, 'input_frame') and self.input_frame.winfo_exists():
            self.input_frame.destroy()

    # ==========================================
    # 1. SHOW ALL CASES (Crime Scene Table 1)
    # ==========================================
    def show_all_cases(self):
        self.clear_view("All Registered Crime Scenes")
        conn = get_connection()
        if not conn: return
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM crime_scene ORDER BY scene_id")
            results = cursor.fetchall()
            if not results:
                self.write_output("No cases found.\n")
            else:
                for i in results:
                    data = (
                        f"SCENE ID            : {i[0]}\n"
                        f"SCENE LOCATION      : {i[1]}\n"
                        f"CRIME TYPE          : {i[2]}\n"
                        f"SCENE DATE          : {i[3]}\n"
                        f"OFFICER INCHARGE    : {i[4]}\n"
                        f"SCENE DESC          : {i[5]}\n"
                        f"PRIORITY LEVEL      : {i[6]}\n"
                        f"CASE STATUS         : {i[7]}\n"
                    )
                    self.write_output(data + ("=" * 80) + "\n\n")
        except Exception as e:
            self.write_output(f"ERROR: {e}\n")
        finally:
            conn.close()

    # ==========================================
    # 2. FULL REPORT (All 4 Tables) - FIXED
    # ==========================================
    def full_report(self):
        self.clear_view("Full Investigation Report (All Tables)")
        conn = get_connection()
        if not conn: return
        try:
            cursor = conn.cursor()
            # FIXED: Added missing comma between s.suspect_id and c.priority_level
            query = """SELECT 
                c.scene_id, c.scene_location, c.crime_type, c.scene_date, c.officer_in_charge, c.case_status, s.suspect_id, c.priority_level,
                s.full_name, s.suspect_age, s.suspect_cnic_no, s.address,
                e.evidence_type, e.evidence_description, e.found_date,
                i.interview_date, i.interview_notes
                FROM crime_scene c
                LEFT JOIN evidence e ON e.scene_id = c.scene_id
                LEFT JOIN suspects s ON s.suspect_id = e.suspect_id
                LEFT JOIN interviews i ON i.scene_id = c.scene_id AND i.suspect_id = s.suspect_id
                ORDER BY c.scene_id"""
            cursor.execute(query)
            results = cursor.fetchall()

            if not results:
                self.write_output("No data or cases found\n")
            else:
                for i in results:
                    data = (
                        f"SCENE ID            : {i[0]}\n"
                        f"SCENE LOCATION      : {i[1]}\n"
                        f"CRIME TYPE          : {i[2]}\n"
                        f"SCENE DATE          : {i[3]}\n"
                        f"OFFICER INCHARGE    : {i[4]}\n"
                        f"CASE STATUS         : {i[5]}\n"
                        f"SUSPECT ID          : {i[6]}\n"
                        f"PRIORITY LEVEL      : {i[7]}\n"
                        f"SUSPECT NAME        : {i[8]}\n"
                        f"SUSPECT AGE         : {i[9]}\n"
                        f"SUSPECT CNIC        : {i[10]}\n"
                        f"SUSPECT ADDRESS     : {i[11]}\n"
                        f"EVIDENCE TYPE       : {i[12]}\n"
                        f"EVIDENCE DESC       : {i[13]}\n"
                        f"EVIDENCE FOUND DATE : {i[14]}\n"
                        f"INTERVIEW DATE      : {i[15]}\n"
                        f"INTERVIEW STATEMENT : {i[16]}\n"
                    )
                    self.write_output(data + ("-" * 100) + "\n\n")
        except Exception as e:
            self.write_output(f"ERROR: {e}\n")
        finally:
            conn.close()

    # ==========================================
    # 3. SMART SEARCH
    # ==========================================
    def smart_search_ui(self):
        self.clear_view("Smart Search (Name, CNIC, Attire, Scar)")
        self.input_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.input_frame.pack(before=self.output_box, pady=10)

        entry = ctk.CTkEntry(self.input_frame, placeholder_text="Enter search keyword...", width=300)
        entry.pack(side="left", padx=10)

        def run_search():
            self.write_output("", clear=True)
            search_key = f"%{entry.get().strip().lower()}%"
            conn = get_connection()
            if not conn: return
            try:
                cursor = conn.cursor()
                query = """SELECT 
                    c.scene_id, c.scene_location, c.crime_type, c.scene_date, c.officer_in_charge, c.case_status, c.priority_level,
                    s.full_name, s.suspect_age, s.suspect_cnic_no, s.address,
                    e.evidence_type, e.found_date,
                    i.interview_date, i.interview_notes
                    FROM crime_scene c
                    LEFT JOIN evidence e ON e.scene_id = c.scene_id
                    LEFT JOIN suspects s ON s.suspect_id = e.suspect_id
                    LEFT JOIN interviews i ON i.scene_id = c.scene_id AND i.suspect_id = s.suspect_id
                    WHERE LOWER(s.scar_mark) LIKE :1 OR LOWER(s.attire) LIKE :2 
                    OR LOWER(s.full_name) LIKE :3 OR LOWER(s.suspect_cnic_no) LIKE :4
                    ORDER BY c.scene_id"""

                cursor.execute(query, [search_key, search_key, search_key, search_key])
                results = cursor.fetchall()
                if not results:
                    self.write_output("No matches found.\n")
                else:
                    for i in results:
                        data = (
                            f"SCENE ID            : {i[0]}\n"
                            f"SCENE LOCATION      : {i[1]}\n"
                            f"CRIME TYPE          : {i[2]}\n"
                            f"SCENE DATE          : {i[3]}\n"
                            f"OFFICER INCHARGE    : {i[4]}\n"
                            f"CASE STATUS         : {i[5]}\n"
                            f"PRIORITY LEVEL      : {i[6]}\n"
                            f"SUSPECT NAME        : {i[7]}\n"
                            f"SUSPECT AGE         : {i[8]}\n"
                            f"SUSPECT CNIC        : {i[9]}\n"
                            f"SUSPECT ADDRESS     : {i[10]}\n"
                            f"EVIDENCE TYPE       : {i[11]}\n"
                            f"EVIDENCE FOUND DATE : {i[12]}\n"
                            f"INTERVIEW DATE      : {i[13]}\n"
                            f"INTERVIEW STATEMENT : {i[14]}\n"
                        )
                        self.write_output(data + ("-" * 100) + "\n\n")
            except Exception as e:
                self.write_output(f"ERROR: {e}\n")
            finally:
                conn.close()

        ctk.CTkButton(self.input_frame, text="Search", command=run_search).pack(side="left")

    # ==========================================
    # 4. ADD CRIME SCENE
    # ==========================================
    def add_crime_ui(self):
        self.clear_view("Add New Crime Scene")
        self.input_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.input_frame.pack(before=self.output_box, pady=10)

        e_id = ctk.CTkEntry(self.input_frame, placeholder_text="Scene ID")
        e_id.grid(row=0, column=0, padx=5, pady=5)
        e_loc = ctk.CTkEntry(self.input_frame, placeholder_text="Location")
        e_loc.grid(row=0, column=1, padx=5, pady=5)
        e_type = ctk.CTkEntry(self.input_frame, placeholder_text="Crime Type")
        e_type.grid(row=0, column=2, padx=5, pady=5)
        e_date = ctk.CTkEntry(self.input_frame, placeholder_text="Date YYYY-MM-DD")
        e_date.grid(row=0, column=3, padx=5, pady=5)

        e_off = ctk.CTkEntry(self.input_frame, placeholder_text="Officer In Charge")
        e_off.grid(row=1, column=0, padx=5, pady=5)
        e_desc = ctk.CTkEntry(self.input_frame, placeholder_text="Description")
        e_desc.grid(row=1, column=1, padx=5, pady=5)
        e_prio = ctk.CTkComboBox(self.input_frame, values=["High", "Medium", "Low"])
        e_prio.set("Medium")
        e_prio.grid(row=1, column=2, padx=5, pady=5)
        e_status = ctk.CTkComboBox(self.input_frame, values=["Open", "Closed"])
        e_status.set("Open")
        e_status.grid(row=1, column=3, padx=5, pady=5)

        def save_crime():
            conn = get_connection()
            if not conn: return
            try:
                cursor = conn.cursor()
                query = """INSERT INTO crime_scene (scene_id, scene_location, crime_type, scene_date, officer_in_charge, scene_description, priority_level, case_status) 
                           VALUES (:1, :2, :3, TO_DATE(:4,'YYYY-MM-DD'), :5, :6, :7, :8)"""
                cursor.execute(query, (e_id.get(), e_loc.get(), e_type.get(), e_date.get(), e_off.get(), e_desc.get(),
                                       e_prio.get(), e_status.get()))
                conn.commit()
                messagebox.showinfo("Success", "Crime Scene Added!")
                self.show_all_cases()
            except Exception as e:
                messagebox.showerror("Error", str(e))
            finally:
                conn.close()

        ctk.CTkButton(self.input_frame, text="Save Record", command=save_crime).grid(row=2, column=0, columnspan=4,
                                                                                     pady=10)

    # ==========================================
    # 5. ADD SUSPECTS, EVIDENCE, INTERVIEW
    # ==========================================
    def add_sei_ui(self):
        self.clear_view("Add Suspect, Evidence & Interview")
        self.input_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.input_frame.pack(before=self.output_box, pady=5)

        s_id = ctk.CTkEntry(self.input_frame, placeholder_text="Suspect ID")
        s_id.grid(row=0, column=0, padx=5, pady=5)
        s_name = ctk.CTkEntry(self.input_frame, placeholder_text="Full Name")
        s_name.grid(row=0, column=1, padx=5, pady=5)
        s_age = ctk.CTkEntry(self.input_frame, placeholder_text="Age")
        s_age.grid(row=0, column=2, padx=5, pady=5)
        s_cnic = ctk.CTkEntry(self.input_frame, placeholder_text="CNIC")
        s_cnic.grid(row=0, column=3, padx=5, pady=5)

        s_gen = ctk.CTkComboBox(self.input_frame, values=["Male", "Female", "Other", "Unknown"])
        s_gen.set("Male")
        s_gen.grid(row=1, column=0, padx=5, pady=5)
        s_att = ctk.CTkEntry(self.input_frame, placeholder_text="Attire")
        s_att.grid(row=1, column=1, padx=5, pady=5)
        s_scar = ctk.CTkEntry(self.input_frame, placeholder_text="Scar/Mark")
        s_scar.grid(row=1, column=2, padx=5, pady=5)
        s_add = ctk.CTkEntry(self.input_frame, placeholder_text="Address")
        s_add.grid(row=1, column=3, padx=5, pady=5)

        e_id = ctk.CTkEntry(self.input_frame, placeholder_text="Evidence ID")
        e_id.grid(row=2, column=0, padx=5, pady=5)
        e_sid = ctk.CTkEntry(self.input_frame, placeholder_text="Scene ID (FK)")
        e_sid.grid(row=2, column=1, padx=5, pady=5)
        e_type = ctk.CTkEntry(self.input_frame, placeholder_text="Evidence Type")
        e_type.grid(row=2, column=2, padx=5, pady=5)
        e_loc = ctk.CTkEntry(self.input_frame, placeholder_text="Storage Loc")
        e_loc.grid(row=2, column=3, padx=5, pady=5)

        e_desc = ctk.CTkEntry(self.input_frame, placeholder_text="Evidence Desc")
        e_desc.grid(row=3, column=0, padx=5, pady=5)
        e_date = ctk.CTkEntry(self.input_frame, placeholder_text="Found Date YYYY-MM-DD")
        e_date.grid(row=3, column=1, padx=5, pady=5)

        i_id = ctk.CTkEntry(self.input_frame, placeholder_text="Interview ID")
        i_id.grid(row=3, column=2, padx=5, pady=5)
        i_date = ctk.CTkEntry(self.input_frame, placeholder_text="Int. Date YYYY-MM-DD")
        i_date.grid(row=3, column=3, padx=5, pady=5)
        i_notes = ctk.CTkEntry(self.input_frame, placeholder_text="Interview Notes", width=300)
        i_notes.grid(row=4, column=0, columnspan=2, padx=5, pady=5)

        def save_sei():
            conn = get_connection()
            if not conn: return
            try:
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO suspects (suspect_id, full_name, suspect_age, suspect_cnic_no, gender, attire, scar_mark, address) VALUES (:1,:2,:3,:4,:5,:6,:7,:8)",
                    (s_id.get(), s_name.get(), s_age.get(), s_cnic.get(), s_gen.get(), s_att.get(), s_scar.get(),
                     s_add.get()))

                cursor.execute(
                    "INSERT INTO evidence (evidence_id, scene_id, suspect_id, evidence_type, storage_location, evidence_description, found_date) VALUES (:1,:2,:3,:4,:5,:6,TO_DATE(:7,'YYYY-MM-DD'))",
                    (e_id.get(), e_sid.get(), s_id.get(), e_type.get(), e_loc.get(), e_desc.get(), e_date.get()))

                cursor.execute(
                    "INSERT INTO interviews (interview_id, suspect_id, scene_id, interview_date, interview_notes) VALUES (:1,:2,:3,TO_DATE(:4,'YYYY-MM-DD'),:5)",
                    (i_id.get(), s_id.get(), e_sid.get(), i_date.get(), i_notes.get()))

                conn.commit()
                messagebox.showinfo("Success", "All 3 records inserted successfully!")
            except Exception as e:
                conn.rollback()
                messagebox.showerror("Error", str(e))
            finally:
                conn.close()

        ctk.CTkButton(self.input_frame, text="Insert All 3 Records", command=save_sei).grid(row=4, column=2,
                                                                                            columnspan=2, pady=10)

    # ==========================================
    # 6. UPDATE STATUS
    # ==========================================
    def update_status_ui(self):
        self.clear_view("Update Case Status & Priority")
        self.input_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.input_frame.pack(before=self.output_box, pady=10)

        e_id = ctk.CTkEntry(self.input_frame, placeholder_text="Scene ID", width=150)
        e_id.pack(side="left", padx=5)

        c_type = ctk.CTkComboBox(self.input_frame, values=["Case Status", "Priority Level"], width=150)
        c_type.set("Case Status")
        c_type.pack(side="left", padx=5)

        c_val = ctk.CTkComboBox(self.input_frame, values=["Open", "Closed", "High", "Medium", "Low"], width=150)
        c_val.pack(side="left", padx=5)

        def update_db():
            conn = get_connection()
            if not conn: return
            try:
                cursor = conn.cursor()
                if c_type.get() == "Case Status":
                    cursor.execute("UPDATE crime_scene SET case_status = :1 WHERE scene_id = :2",
                                   (c_val.get(), e_id.get()))
                else:
                    cursor.execute("UPDATE crime_scene SET priority_level = :1 WHERE scene_id = :2",
                                   (c_val.get(), e_id.get()))
                conn.commit()
                messagebox.showinfo("Success", f"Scene {e_id.get()} updated!")
                self.show_all_cases()
            except Exception as e:
                messagebox.showerror("Error", str(e))
            finally:
                conn.close()

        ctk.CTkButton(self.input_frame, text="Update", command=update_db).pack(side="left", padx=5)

    # ==========================================
    # 7. DELETE CASE (With 2 Options)
    # ==========================================
    def delete_case_ui(self):
        self.clear_view("Delete Records")
        self.input_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.input_frame.pack(before=self.output_box, pady=10)

        del_mode = ctk.CTkComboBox(self.input_frame, values=["1. Delete by Scene ID", "2. Delete by Suspect ID"],
                                   width=200)
        del_mode.set("1. Delete by Scene ID")
        del_mode.pack(side="left", padx=10)

        e_id = ctk.CTkEntry(self.input_frame, placeholder_text="Enter ID Number", width=150)
        e_id.pack(side="left", padx=10)

        def delete_db():
            if not messagebox.askyesno("Confirm", "Are you sure you want to delete this record permanently?"): return
            conn = get_connection()
            if not conn: return
            try:
                cursor = conn.cursor()
                target_id = e_id.get()

                if "Scene" in del_mode.get():
                    cursor.execute("DELETE FROM interviews WHERE scene_id = :1", (target_id,))
                    cursor.execute("DELETE FROM evidence WHERE scene_id = :1", (target_id,))
                    cursor.execute("DELETE FROM crime_scene WHERE scene_id = :1", (target_id,))
                else:
                    cursor.execute("DELETE FROM interviews WHERE suspect_id = :1", (target_id,))
                    cursor.execute("DELETE FROM evidence WHERE suspect_id = :1", (target_id,))
                    cursor.execute("DELETE FROM suspects WHERE suspect_id = :1", (target_id,))

                conn.commit()
                messagebox.showinfo("Success", "Records deleted successfully.")
                self.show_all_cases()
            except Exception as e:
                conn.rollback()
                messagebox.showerror("Error", str(e))
            finally:
                conn.close()

        ctk.CTkButton(self.input_frame, text="Delete Permanently", fg_color="#A32D2D", command=delete_db).pack(
            side="left")

    # ==========================================
    # 8. CASE SUMMARY
    # ==========================================
    def case_summary(self):
        self.clear_view("Case Summary Statistics")
        conn = get_connection()
        if not conn: return
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM crime_scene")
            total = cursor.fetchone()[0]
            cursor.execute("SELECT COUNT(*) FROM crime_scene WHERE case_status = 'Closed'")
            closed = cursor.fetchone()[0]
            cursor.execute("SELECT COUNT(*) FROM crime_scene WHERE case_status = 'Open'")
            opened = cursor.fetchone()[0]
            cursor.execute("SELECT COUNT(*) FROM crime_scene WHERE priority_level = 'High'")
            high = cursor.fetchone()[0]

            stats = (
                "==================================================\n"
                "             STATISTICS & CASE SUMMARY\n"
                "==================================================\n\n"
                f"TOTAL CASES REGISTERED    :  {total}\n\n"
                f"TOTAL CLOSED CASES        :  {closed}\n\n"
                f"TOTAL OPEN CASES          :  {opened}\n\n"
                f"TOTAL HIGH PRIORITY CASES :  {high}\n\n"
                "==================================================\n"
            )
            self.write_output(stats)
        except Exception as e:
            self.write_output(f"ERROR: {e}\n")
        finally:
            conn.close()


if __name__ == "__main__":
    app = DFEL_System()
    app.mainloop()