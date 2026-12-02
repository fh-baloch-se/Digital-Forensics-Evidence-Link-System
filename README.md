# Digital Forensics and Evidence Link System

A Python + Oracle database project that helps investigators keep crime scenes, suspects, evidence and interview statements linked together in one place, instead of in separate paper files.

It has two interfaces on top of the same database: a **terminal menu application** and a **desktop GUI** built with CustomTkinter.

**Course:** Database Systems (4th semester), The Islamia University of Bahawalpur
**Developed by:** Fida Hussain (FH Baloch)

## Features
- View all crime cases
- Full investigation report (crime scene + suspect + evidence + interview, joined with `LEFT JOIN`)
- **Smart search** by suspect name, CNIC, attire or scar/mark (`LIKE` across multiple columns)
- Add new crime scenes
- Add suspects, evidence and interviews together
- Update case status (Open / Closed) and priority level (High / Medium / Low)
- Delete a case or a suspect safely (child tables are cleared first, so foreign keys do not break)
- Case summary: total, open, closed and high-priority cases

## Screenshot

**Smart Search in the GUI**

![Smart Search in the GUI](docs/images/gui-smart-search.png)

## Database Design

Four linked tables. `evidence` and `interviews` are the linking tables, and each has two foreign keys.

```mermaid
erDiagram
    CRIME_SCENE ||--o{ EVIDENCE : "has"
    SUSPECTS |o--o{ EVIDENCE : "linked to"
    CRIME_SCENE ||--o{ INTERVIEWS : "has"
    SUSPECTS ||--o{ INTERVIEWS : "gives"

    CRIME_SCENE {
        number scene_id PK
        varchar scene_location
        varchar crime_type
        date scene_date
        varchar officer_in_charge
        varchar scene_description
        varchar priority_level
        varchar case_status
    }
    SUSPECTS {
        number suspect_id PK
        varchar full_name
        number suspect_age
        varchar suspect_cnic_no
        varchar gender
        varchar attire
        varchar scar_mark
        varchar address
    }
    EVIDENCE {
        number evidence_id PK
        number scene_id FK
        number suspect_id FK
        varchar evidence_type
        varchar storage_location
        varchar evidence_description
        date found_date
    }
    INTERVIEWS {
        number interview_id PK
        number suspect_id FK
        number scene_id FK
        date interview_date
        varchar interview_notes
    }
```

## Technologies Used
- Python 3
- Oracle Database (SQL)
- `oracledb` driver (connects Python to Oracle)
- CustomTkinter (desktop GUI)

## Project Structure
```
├── database/
│   └── DF_Evidence_system.sql    # tables, sample data and all queries
├── src/
│   ├── terminal_app.py           # terminal menu version
│   └── gui_app.py                # CustomTkinter GUI version
├── docs/
│   ├── Project_Proposal.pdf
│   ├── Project_Presentation.pdf
│   └── images/
├── requirements.txt
└── README.md
```

## How to Run
1. Install Python 3 and an Oracle database (for example Oracle XE).
2. Install the libraries:
   ```
   pip install -r requirements.txt
   ```
3. Run `database/DF_Evidence_system.sql` in SQL Developer (or any Oracle SQL client) to create the tables and load the sample data.
4. Open `src/terminal_app.py` and `src/gui_app.py` and set your own database details at the top of each file:
   ```python
   DB_USER = "YOUR_USER"
   DB_PASSWORD = "YOUR_PASSWORD"
   DB_DSN = "localhost:1521/xe"
   ```
5. Start the program:
   ```
   python src/terminal_app.py     # terminal version
   python src/gui_app.py          # GUI version
   ```

## Notes
- All names, CNIC numbers and cases in the sample data are made up for testing.
- The GUI (`gui_app.py`) was built with AI assistance. The database design, SQL and the terminal application are my own work.
- Database login details are not stored in this repository. Add your own before running.

## Future Improvements
- Login system for investigators
- Search by date range
- Export a case report to PDF
