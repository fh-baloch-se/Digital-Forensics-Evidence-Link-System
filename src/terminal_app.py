# ============================================================
# START WITH NAME OF ALLAH
# PROJECT : DIGITAL FORENSICS AND EVIDENCE LINK SYSTEM
# Python  work
# ============================================================

import oracledb as myConn
# ---------- DATABASE SETTINGS (change these to your own) ----------
DB_USER = "YOUR_USER"
DB_PASSWORD = "YOUR_PASSWORD"
DB_DSN = "localhost:1521/xe"
# -----------------------------------------------------------------

def connection():
    try:
        conn = myConn.connect(user=DB_USER, password=DB_PASSWORD, dsn=DB_DSN)
        return conn
    except myConn.Error as e:
        print(f"Error {e}")



#=====================================================================
# 1st Function show All cases
#In this function fetchall & display all cases from crime_scene table 1
# In simple and easy to readable
#======================================================================
def show_all_cases():
    print("\n",'=' * 80)
    print("ALL CASES:")
    print("\n")
    conn = connection() #connection or like a bridge  btw pyhton and oracle databse
    if conn is None:
        return
    # curser is like a messenger or delivery boy btw pyhton and database
    cursor = conn.cursor()
    #execute is the action of sending  SQL quries or passing
    cursor.execute("SELECT *FROM crime_scene ORDER BY scene_id")

    # It collects all data and store in case_results in the form list of tuple like[(100,'mobile theif)
    case_results = cursor.fetchall() #if table is empty , fetchall return empty list [] not None
    if not case_results:
        print("No cases found")
    else:
        for i in case_results:
            print("\n",'*' * 50)
            print(F"SCENE ID:  {i[0]}")
            print(F"SCENE LOCATION:  {i[1]}")
            print(F"CRIME TYPE:  {i[2]}")
            print(F"SCENE DATE:  {i[3]}")
            print(F"OFFICER INCHARGE:  {i[4]}")
            print(F"SCENE DESC:  {i[5]}")
            print(F"PRIORITY LEVEL:  {i[6]}")
            print(F"CASE STATUS:  {i[7]}")
    cursor.close()
    conn.close()

# show_all_cases()

#=====================================================================
# 2st Function show Full report all cases 4 tables
#In this function fetchall & display full report cases from all tables
# In simple and easy to readable form
#======================================================================
def full_report_all_cases():
    print("\n",'=' * 80)
    print("FULL REPORTS OF ALL CASES:")
    print("\n")

    # connection
    conn = connection()
    if conn is None:
        return
    cursor = conn.cursor()
    cursor.execute("""SELECT 
        --crime_scene
        c.scene_id,
        c.scene_location,
        c.crime_type,
        c.scene_date,
        c.officer_in_charge,
        c.case_status,
        c.priority_level,
        
        --suspect 
        s.suspect_id,
        s.full_name AS suspect_name,
        s.suspect_age,
        s.suspect_cnic_no,
        s.address AS suspect_address,
        
        --evidance 
        e.evidence_type,
        e.evidence_description,
        e.found_date AS evidence_found_date,
        
        --interview
        i.interview_date,
        i.interview_notes
FROM crime_scene c
LEFT JOIN
            evidence e ON e.scene_id = c.scene_id
LEFT JOIN 
            suspects s ON s.suspect_id = e.suspect_id
LEFT JOIN
            interviews i ON i.scene_id  = c.scene_id AND i.suspect_id = s.suspect_id
ORDER BY c.scene_id""")


    # now store all data in result using fetchall
    results = cursor.fetchall()
    if not results :
        print("No data or cases found")
    else:
        for i in results:
            print('-'* 100)
            print(f"SCENE ID            : {i[0]}")
            print(f"SCENE LOCATION      : {i[1]}")
            print(f"CRIME TYPE          : {i[2]}")
            print(f"SCENE DATE          : {i[3]}")
            print(f"OFFICER INCHARGE    : {i[4]}")
            print(f"CASE STATUS         : {i[5]}")
            print(f"PRIORITY LEVEL      : {i[6]}")
            print(F"suspect id is        :{i[7]}")
            print(f"SUSPECT NAME        : {i[8]}")
            print(f"SUSPECT AGE         : {i[9]}")
            print(f"SUSPECT CNIC        : {i[10]}")
            print(f"SUSPECT ADDRESS     : {i[11]}")
            print(f"EVIDENECE TYEP      : {i[12]}")
            print(f"EVIDENCE DESC       : {i[13]}")
            print(f"EVIDENCE FOUND DATE : {i[14]}")
            print(f"INTERVIEW DATE      : {i[15]}")
            print(f"INTERVIEW STATEMENT : {i[16]}")
    cursor.close()
    conn.close()
# full_report_all_cases()
#=====================================================================
# 3RD Function :Smart Search Feature
#In this you can search (suspect name ,scar Mark , Attire or suspect CNIC)
# In simple and easy to readable form
#======================================================================
def smart_search():
    search_input = input("You can search (SUSPECT NAME , SUSPECT CNIC , ATTIRE , SCAR MARK.) :").lower().strip()
    search_key = f"%{search_input}%" # set Wildcards
    conn = None
    cursor = None
    try:
        conn = connection()
        cursor = conn.cursor()

        query = """SELECT 
            c.scene_id,
            c.scene_location,
            c.crime_type,
            c.scene_date,
            c.officer_in_charge,
            c.case_status,
            c.priority_level,
            s.full_name AS suspect_name,
            s.suspect_age,
            s.suspect_cnic_no,
            s.address AS suspect_address,
            e.evidence_type,
            e.found_date,
            i.interview_date,
            i.interview_notes
            
    FROM crime_scene c
    LEFT JOIN 
                evidence e ON e.scene_id = c.scene_id
    LEFT JOIN 
                suspects s ON s.suspect_id = e.suspect_id
    LEFT JOIN 
                interviews i ON i.scene_id = c.scene_id AND i.suspect_id = s.suspect_id
    WHERE 
                LOWER(s.scar_mark)       LIKE :1
            OR LOWER(s.attire)          LIKE :2
            OR LOWER(s.full_name)       LIKE :3
            OR LOWER(s.suspect_cnic_no) LIKE :4
    ORDER BY c.scene_id"""

        cursor.execute(query,[search_key,search_key,search_key,search_key])
        search_results = cursor.fetchall()
        if not search_results:
            print(f"No case founded or : '{search_key}' not matched")
        else:
            for i in search_results:
                print('-'* 100)
                print(f"SCENE ID            : {i[0]}")
                print(f"SCENE LOCATION      : {i[1]}")
                print(f"CRIME TYPE          : {i[2]}")
                print(f"SCENE DATE          : {i[3]}")
                print(f"OFFICER INCHARGE    : {i[4]}")
                print(f"CASE STATUS         : {i[5]}")
                print(f"PRIORITY LEVEL      : {i[6]}")
                print(f"SUSPECT NAME        : {i[7]}")
                print(f"SUSPECT AGE         : {i[8]}")
                print(f"SUSPECT CNIC        : {i[9]}")
                print(f"SUSPECT ADDRESS     : {i[10]}")
                print(f"EVIDENECE TYPE      : {i[11]}")
                print(f"EVIDENCE FOUND DATE : {i[12]}")
                print(f"INTERVIEW DATE      : {i[13]}")
                print(f"INTERVIEW STATEMENT : {i[14]}")
    except Exception as e:
        print("Database Error:",e)
    finally:
        if 'cursor' in locals() and cursor is not None:  # locals it mean check in this function if there is any cursor local varaible exsists.
            cursor.close()
        if 'conn' in locals() and conn is not None:  # Check if conn exists
            conn.close()
    print(" 'connection closed safely' ")

# smart_search()

#=====================================================================
# 4 th Function :ADD IN CRIME ( insert data into crime_scene table1)
#In this you can ADD or insert data into crime scene
#======================================================================
def add_in_crime_scene():
    print('\n' ,'*'*100)
    print("ADD OR INSERT VALUES IN CRIME_SCENE:")
    print('-'*100)
    conn = None
    cursor = None

    try:

        scene_id = int(input("Enter scene ID : ")) # MUST BE NUMBER AND NOT NULL VALUE

        scene_location  = input("Enter scene location (NOT NULL) : ").strip() # NOT NULL

        crime_type = input("Enter crime type (NOT NULL) :").strip() # NOT NUL
        scene_date = input("Enter scene date (YYYY-MM-DD), (NOT NULL) :").strip()#  NOT NULL
        officer_in_charge = input("Enter officer in charge Name :").strip()
        scene_description = input("Enter scene description  :").strip()

        priority_level = input("Enetr priority level ( by default Medium,(Medium , Low, High)) : ").strip().capitalize() or 'Medium' # by default set medium
        case_status = input("Enter case status (by default Open (Open/closed)) :").strip().capitalize() or 'Open' # by default set medium


        # query
        query = """INSERT INTO crime_scene (
        scene_id,scene_location,crime_type,scene_date,officer_in_charge,scene_description,
        priority_level,case_status)
        VALUES(:1,:2,:3,TO_DATE(:4,'YYYY-MM-DD'),:5,:6,:7,:8) """ # :NUMBERS ARE  PLACE HOLDERS

        insert_val = (scene_id,scene_location,crime_type,scene_date,officer_in_charge,scene_description,priority_level,case_status)
        conn = connection()
        if conn is None:
            return
        cursor = conn.cursor()
        cursor.execute(query,insert_val)
        total_insert = cursor.rowcount # rowcount count the rows , how many rows are added
        conn.commit()
        print(f"{total_insert} rows inserted successfully.")


    except ValueError:
        print("Input error, scene id must be number :")
    except Exception as e:
        print("Database error ",e)

    finally:
        if 'cursor' in locals() and cursor is not None: # locals it mean check in this function if there is any cursor local varaible exsists.
            cursor.close()
        if 'conn' in locals() and conn is not  None: #Check if conn exists
            conn.close()
        print("connection closed safely")

# add_in_crime_scene()


# =====================================================================
# 5 th Function :ADD IN SUSPECTS,EVIDENCE,INTERVIEW
# ( insert data in these 3 tables)
# In this you can ADD or insert data in this 3 tables.
# ======================================================================
def add_suspects_evidence_interviews():
    print('\n', '*' * 100)
    print("ADD OR INSERT VALUES IN SUSPECTS,EVIDENCE,INTERVIEW:")
    print('-' * 100)
    conn = None
    cursor = None

    try:
        #suspects table data take from user
        suspect_id = int(input("Enter suspect ID (Must be a number) : "))
        full_name = input("Enter suspect Full Name :").strip().capitalize()
        suspect_age = int(input("Enter suspect age (Must be a number)"))
        suspect_cnic_no = input("Enter suspect CNIC Number (mFormat: 00000-0000000-0)) :").strip()
        gender = input("Enter suspect Gender ('Male', 'Female', 'Other','Unknown') :").strip().capitalize()
        attire = input("Enter suspect Attire  :").strip().lower()
        scar_mark = input("Enter suspect Scar Mark :").strip().lower()
        address = input("Enter suspect Address :").strip().lower()

        #evidence table data take from user
        evidence_id = int(input("Enter evidence ID(must be Number) :"))
        scene_id = int(input("Enter scene ID (Must exist in Crime Scene T1 (number)) :"))
         # suspect_id = int(input("Enter suspect ID (Must exist in suspect T2 (number)) :")) # isko khatm kar oper wala iski jaga rakty hy
        evidence_type = input("Enter evidence type (Not Null ):").strip().lower()
        storage_location = input("Enter storage location (NOT NULL) :").strip().lower()
        evidence_description = input("Enter evidence description  :").strip().lower()
        found_date = input("Enter evidence date (YYYY-MM-DD) :").strip()

        #Interviews table
        interview_id= int(input("Enter interview id (must be Number) :"))
        # suspect_id = int(input("Enter suspect id (Must exists in suspects table 2) :"))
        # scene_id = int(input("Enter scene id (Must be exists in Crme scene table 1  :"))
        interview_date = input("Enter Interview date(format YYYY-MM-DD) :").strip()
        interview_notes = input("Enter interview notes/statement :").strip().lower()


        query_sus = """INSERT INTO suspects(
        suspect_id,full_name,suspect_age,suspect_cnic_no,gender,attire,scar_mark,address
        )
        VALUES(:1,:2,:3,:4,:5,:6,:7,:8)"""

        val_sus =(suspect_id,full_name,suspect_age,suspect_cnic_no,gender,attire,scar_mark,address)

        query_evidence = """ INSERT INTO evidence(
        evidence_id,scene_id,suspect_id,evidence_type,storage_location,evidence_description,
        found_date)
        VALUES(:1,:2,:3,:4,:5,:6,TO_DATE(:7,'YYYY-MM-DD'))"""

        val_evi = (evidence_id,scene_id,suspect_id,evidence_type,storage_location,evidence_description,found_date)

        query_interview = """ INSERT INTO interviews(
        interview_id,suspect_id,scene_id,interview_date,interview_notes)
        VALUES(:1,:2,:3,TO_DATE(:4,'YYYY-MM-DD'),:5)"""

        val_interview = (interview_id,suspect_id,scene_id,interview_date,interview_notes)

        conn = connection()
        if conn is None:
            return
        cursor = conn.cursor()

        #suspect table datA enter
        cursor.execute(query_sus,val_sus)

        #evidence table data enter
        cursor.execute(query_evidence,val_evi)

        #interviews table data entry
        cursor.execute(query_interview,val_interview)


        conn.commit()
        print(F" 1 row  inserted in each suspects , evidence and interview successfully.")
    except ValueError:
        print("Input Error pls check IDs Must be numbers:")
    except Exception as e:
        conn.rollback()
        print("Error database ",e)
    finally:
        if 'cursor' in locals() and  cursor is not None:
            cursor.close()
        if 'conn' in locals() and conn is not None:
            conn.close()
        print("successfully connection closed")

# add_suspects_evidence_interviews()

#=====================================================================
# 6 th Function :Case Status update and also update priority level
# (In this function you can easly change case status
# and priority level)
#======================================================================

def update_Case_Status():
    print('\n', '*' * 100)
    print("UPDATE CASE STATUS AND PRIORITY LEVEL ")
    print('-' * 100)
    print("For update case Status (Open/closed) please choose [1]:")
    print("For update case Priority Level plz choose [2]:")
    choice = input("Plz Enter you are choice [1 or 2] :")
    scene_id = None

    try:
        scene_id = int(input("Enter scene ID [must be number] :"))
    except ValueError:
        print("Input Error pls check scene ID Must be numbers:")
        return  # ta ke next lines ko run na hona parhy

    #Now connection
    conn = connection()
    if conn is None:
        return
    cursor = None
    try:
        cursor = conn.cursor()
        if choice == '1':
            new_status = input("Enter new status (Open/Closed) :").strip().capitalize()
            query_status = """
            UPDATE crime_scene
            SET case_status = :1
            WHERE scene_id = :2 """
            status_val = (new_status,scene_id)

            cursor.execute(query_status,status_val)


        elif choice == '2':
            priority_level = input("Enter priority_level [Medium , low , High] :").strip().capitalize() or 'Medium'
            query_priority_level = """
            UPDATE crime_scene 
            SET priority_level = :1
            WHERE scene_id = :2"""

            priority_val = (priority_level,scene_id)
            cursor.execute(query_priority_level,priority_val)
        else:
            print("invalid choice")
            return
        if cursor.rowcount == 0:
            print(f"No rows found with Scene id :{scene_id}")
            print("Plz try again &  make sure scene id exists in database")
        else:
            conn.commit()
            print(f" scene ID :{scene_id}  case updated successfully")

    except Exception as e:
        print("database error :",e)
    finally:
        if 'cursor' in locals() and cursor is not None:
            cursor.close()
        if 'conn' in locals() and conn is not None:
            conn.close()

# update_Case_Status()

#===============================================================================
#7th Function: DELETE CASE RECORDS (Handling Foreign Key Constraints)
# This function deletes a case and its all related records from 3 tables.
# We must delete from Child tables (interviews, evidence) first,
# then from the Parent table (crime_scene) to avoid  errors. and also a
# specific suspect delete record
#===============================================================================

def delete_case():
    print('\n', '*' * 100)
    print("Delete Records ")
    print('\n', '*' * 100)

    print(" 1. Delete all related records by [scene ID]")
    print("2. delete a specific suspect record by [suspect id] ")
    choice = int(input("Choice [1 or 2] :"))
    if choice > 2 or choice < 1:
        print("invalid choice")
        return
    else:
        conn = connection()
        if conn is None:
            return
        cursor = None
        try:
            cursor = conn.cursor()
            if choice == 1:
                scene_id =int(input("Enter scene ID [must be number] to delete all related records :"))
                confirm =input(f"are you sure to delete all records of this scene ID:{scene_id} [Yes/No] : ").strip().lower()
                if confirm !='yes':
                    print("deletion cancelled: ",scene_id)
                    return
                else:
                    del_interviews = """DELETE FROM interviews
                    WHERE scene_id = :1"""
                    del_interviews_val = (scene_id,) # comma tuple rule
                    # first child table interviews delete related
                    cursor.execute(del_interviews,del_interviews_val)

                    del_evidence = """DELETE FROM evidence 
                    WHERE scene_id = :2"""
                    del_evidences_val = (scene_id,)  #comma tuple rule
                    # second  child table evidence delete related
                    cursor.execute(del_evidence,del_evidences_val)


                    del_crime_scene = """DELETE  FROM crime_scene
                    WHERE scene_id = :3"""
                    del_crime_scene_val = (scene_id,)  #comma tuple rule
                    # 3rd  Parent  table crime scene delete related
                    cursor.execute(del_crime_scene,del_crime_scene_val)
            elif choice == 2:
                suspect_id = int(input("Enter suspect ID [must be number] to delete suspect records :"))
                confirm = input(f"are you sure[yes/No] you want to delete suspect id : {suspect_id}").strip().lower()
                if confirm !='yes':
                    print("deletion cancelled: ",suspect_id)
                else:
                    # first remove from child table interviews
                    query_interviews ="""DELETE FROM interviews
                    WHERE suspect_id = :1"""
                    query_interviews_val = (suspect_id,)
                    cursor.execute(query_interviews,query_interviews_val)

                    # second child table
                    query_evidence = """DELETE FROM evidence 
                    WHERE suspect_id = :2"""
                    query_evidences_val = (suspect_id,) #comma tuple rule
                    cursor.execute(query_evidence,query_evidences_val)

                    #now suspects se khud
                    query_suspects = """DELETE FROM suspects 
                    WHERE suspect_id = :3"""
                    q_suspects_val = (suspect_id,)
                    cursor.execute(query_suspects,q_suspects_val)

            else:
                print("invalid choice aur id numbers error")
                return
            if  cursor.rowcount == 0:
                print(f"No rows found ")
            else:
                print("Successfully deleted records ")
                conn.commit()
        except Exception as e:
            conn.rollback()
            print("Error database ",e)
        finally:
            if 'cursor' in locals() and cursor is not None:
                cursor.close()
            if 'conn' in locals() and conn is not None:
                conn.close()

# delete_case()



# ===================================================================
# 8 th function : CASE SUMMARY
# in this function you can check how many  cases are open
# or closed , and also you can check total cases, & high priority cases
# =====================================================================
def case_summary():
    print('\n', '*' * 100)
    print("CASE SUMMARY TOTAL CASES & HIGH PRIORITY CASES")
    print('\n', '*' * 100)

    conn = connection()
    cursor = None
    if conn is None:
        return
    try:
        cursor = conn.cursor()

        # total cases
        cursor.execute("""SELECT COUNT(*) FROM crime_scene""")
        q_total_cases = cursor.fetchall()[0][0]

        # only closed cases
        cursor.execute("""SELECT COUNT(*) 
        FROM crime_scene
        WHERE case_status = 'Closed'""")
        closed_cases = cursor.fetchall()[0][0] # yeh list of tuple ko khatm karne kilye

        #open cases
        cursor.execute("""SELECT COUNT(*) 
        FROM crime_scene
        WHERE case_status = 'Open'""")
        open_cases = cursor.fetchall()[0][0]

        #high priority level
        cursor.execute("""SELECT COUNT(*) 
        FROM crime_scene
        WHERE priority_level = 'High'""")
        high_cases = cursor.fetchall()[0][0]

        print('\n', '=' * 100)
        print(f"TOTAL CASES REGISTERED: {q_total_cases}")
        print(f"TOTAL CLOSED CASES    : {closed_cases}")
        print(f"TOTAL OPEN CASES : {open_cases}")
        print(f"TOTAL HIGH PRIORITY CASES: {high_cases}")
        print('\n', '=' * 100)
    except Exception as e:
        print(f'Databse error: {e}')
    finally:
        if 'cursor' in locals() and cursor is not None:
            cursor.close()
        if 'conn' in locals() and conn is not None:
            conn.close()

# case_summary()


def main_menu():
    while True:
        print("\n" + "||" + "═" * 60 + "||")
        print("DIGITAL FORENSICS AND EVIDENCE LINK SYSTEM ")
        print("||" + "═" * 60 + "||")
        print('\n')

        print("  [1] View All Cases Crime (Scenes Table):")
        print("  [2]  Full Investigation Report (All Tables) :")
        print("  [3] Smart Search (Suspect Name, CNIC, scar_Mark,Attire :)")
        print("  [4]  Register or ADD New Crime Scene :")
        print("  [5] Add Suspects, Evidence & Interviews :")
        print("  [6] Update Case Status & Priority Level :")
        print("  [7] Delete Records (All or Suspect) :")
        print("  [8] View Statistics & Case Summary :")
        print("  [0] Exit System Goodbye :")
        print("-" * 60)

        try:
            choice = int(input("Please select an Option [0 to 8]:"))
            if choice == 1:
                show_all_cases()
            elif choice == 2:
                full_report_all_cases()
            elif choice == 3:
                smart_search()
            elif choice == 4:
                add_in_crime_scene()
            elif choice == 5:
                add_suspects_evidence_interviews()
            elif choice == 6:
                update_Case_Status()
            elif choice == 7:
                delete_case()
            elif choice == 8:
                case_summary()
            elif choice == 0:
                print("Thank you for using my project")
                print("Allah Hafiz")
                break
            else:
                print("invalid choice plz choose from 0 to 8")
            continue_key = input("Press Enter to continue:").strip()
        except Exception as e:
            print(f"Error in main menu : {e}")
            continue_key = input("Press Enter to continue:").strip()

main_menu()
