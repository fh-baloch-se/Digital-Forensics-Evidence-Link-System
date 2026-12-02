--==========================================================
----START WITH NAME OF ALLAH 
--PROJECT TITLE :DIGITAL FORENSICS AND EVIDENCE LINK SYSTEM
--==========================================================


--==========================================================
--=>IF DROP NEED . for testing purpose
--(CASCADE CONSTRAINTS):Removes the table and breaks all its
--relationship 
--links (foreign keys) to avoid errors
-- DROP Removes tables in reverse order of dependencies to avoid constraint errors.
--==========================================================
--DROP TABLE interviews  CASCADE CONSTRAINTS; --(TABLE 4)
--DROP TABLE evidence    CASCADE CONSTRAINTS; --(TABLE 3)
--DROP TABLE suspects    CASCADE CONSTRAINTS; --(TABLE 2)
--DROP TABLE crime_scene CASCADE CONSTRAINTS; --(TABLE 1)



--CREATING TABLES
--===========================================================
--1ST TABLE CRIME_SCENE 
--This table stores primary details of the location
--where evidence was collected and what type of crime happend.
--============================================================

 CREATE TABLE
            crime_scene(
                        scene_id NUMBER(15) PRIMARY KEY,
                        scene_location VARCHAR2(100) NOT NULL,
                        crime_type VARCHAR2(60)NOT NULL,
                        scene_date DATE NOT NULL,
                        officer_in_charge VARCHAR2(50),
                        scene_description VARCHAR2(600) ,
                        priority_level VARCHAR2(10) DEFAULT 'Medium' 
                        CHECK (priority_level IN ('High', 'Medium', 'Low')), --  Priorrity level in teeno mein se hona chaye
                        case_status varchar2(10) DEFAULT 'Open'
                        CHECK (case_status IN('Open','Closed'))
);

--============================================================
--2nd TABLE SUSPECTS
-- suspect_id is primary key for this table, and
--suspect details like mark , info etc
--=============================================================
CREATE TABLE 
           suspects(
                    suspect_id  NUMBER(15) PRIMARY KEY ,
                    full_name VARCHAR2(70) NOT NULL,
                    suspect_age NUMBER(3),
                    suspect_cnic_no VARCHAR2(15),
                    gender VARCHAR2(10) CHECK (gender IN ('Male', 'Female', 'Other','Unknown')), -- only these values allowed
                    attire VARCHAR2(100), --clothes shoes etc 
                    scar_mark VARCHAR2(100), --physical mark tatto , black dot etc
                    address VARCHAR2(200) 
);

--============================================================
--3rd TABLE EVIDENCES
--This is the most important table , 
--this table link scenes and suspects together
---- using foreign keys for scene_id and suspect_id using 
--FOREIGN KEYS ( 2 FK)
--============================================================
CREATE TABLE 
           evidence(
                    evidence_id NUMBER(15) PRIMARY KEY,
                    scene_id NUMBER(15) NOT NULL, --(crime_scene TABEL 1)
                    suspect_id  NUMBER(15), --(suspect TABLE 2)
                    evidence_type VARCHAR2(100) NOT NULL,
                    storage_location VARCHAR2(100),
                    evidence_description VARCHAR2(500),
                    found_date DATE,
                    
                    -- 1st FOREIGN KEY ,link to crime_scene (TABLE 1)
                    CONSTRAINT fk_scene_id
                    FOREIGN KEY (scene_id)
                    REFERENCES crime_scene(scene_id),
                    
                    --2nd FOREIGN KEY, link to suspects ( TBALE 2)
                    CONSTRAINT fk_suspect_id
                    FOREIGN KEY (suspect_id) 
                    REFERENCES suspects(suspect_id)
);                  

--============================================================
--4rd TABLE INTERVIEWS
---what suspect said in interview is saved here
-- transcript column for long statement
-- linked with suspect id to know who gave statement
--FOREIGN KEYS ( 2 FK)
--============================================================
CREATE TABLE
           interviews(
                      interview_id NUMBER(15) PRIMARY KEY,
                      suspect_id NUMBER(15) NOT NULL, --(suspect TABLE 2)
                      scene_id NUMBER(15) NOT NULL, --(crime_scene TABLE 1)
                      interview_date DATE NOT NULL,
                      interview_notes VARCHAR2(800), --(statement interview)
                      
                      --1st FOREIGN KEY, link to suspect TABLE 2
                      CONSTRAINT fk_int_suspect_id
                      FOREIGN KEY(suspect_id)
                      REFERENCES suspects(suspect_id),
                      
                      --2nd FOREIGN KEY , LINK to crime_scene ( TABLE 1)
                      CONSTRAINT fk_int_scene_id
                      FOREIGN KEY(scene_id) 
                      REFERENCES crime_scene(scene_id)
);


--===============================================================
--SECTION INSERTING VALUSE ( SAMPLE DATA)
--===============================================================

----------------------------------------------------------------
--Inserting data in crime_scene ( TABLE1)
--5 Rows for testing 
----------------------------------------------------------------

INSERT INTO crime_scene (scene_id, scene_location, crime_type, scene_date, officer_in_charge, scene_description,priority_level, case_status)
                     VALUES(    
                            100,
                            'Lahore Railway Station',
                            'Mobile theft',
                            TO_DATE('2025-09-11','YYYY-MM-DD'),
                            'Officer Kamran khan',
                            'suspect stole mobile from passenger bag',
                            'Medium',
                            'Closed'
);
             
--2nd row
INSERT INTO crime_scene (scene_id, scene_location, crime_type, scene_date, officer_in_charge, scene_description, priority_level, case_status)
                    VALUES(
                            200,
                            'Hub Chowki near Dagree college Gali No 10',
                            'House robbary',
                            TO_DATE('2026-03-04','YYYY-MM-DD'),
                            'SHO Haji latif khan',
                            'Night time robbery happened, 3 suspects entered in house via broken wall.
House owner reported that 5 tola Gold and digital devices are missing (Iphone 17 pro,15 pro max).
Some fingerprints found on table in the room.',
                            'High',
                            'Open'
);
                    
--3rd row
INSERT INTO crime_scene (scene_id, scene_location, crime_type, scene_date, officer_in_charge, scene_description, priority_level, case_status)
                    VALUES(
                            300,
                            'Dera Murad jamali near Bangulzai Plaza, Main Parking',
                            'Car Theft',
                            TO_DATE('2025-12-29','YYYY-MM-DD'),
                            'Officer Ahmed Ali',
                            'White color Mehran (1999 model), Reg_no MJ-0101, stolen at afternoon.
No glass broken , suspect likely use master key. CCTV footage shows two masked individuals',
                            'Low',
                            'Open'
                            
         );
         
--    4th row
INSERT INTO crime_scene (scene_id, scene_location, crime_type, scene_date, officer_in_charge, scene_description, priority_level, case_status)
                    VALUES( 
                            400,
                            'Usta Muhammad Jinnah road Mobile market Near pappu Medical store',
                            'Mobile Shop Robbery',
                            TO_DATE('2024-09-08','YYYY-MM-DD'),
                            'Inspector Usman Ali',
'A man enter in Mobile shop with a Gun. He took 500000 (lakhs) PKR rupes and some expensive smart phones.
People nearby cought the thief while he was running away, then police recoverd the money and smartphones.',
                            'Medium',
                            'Closed'
        );
        
--5th row
INSERT INTO crime_scene (scene_id, scene_location, crime_type, scene_date, officer_in_charge, scene_description, priority_level, case_status)
                    VALUES( 
                            500,
                            'Bahawalpur University Chowk',
                            'Invoice Fraud',
                            TO_DATE('2025-12-06','YYYY-MM-DD'),
                            'Detective Muhammad Anwar',
                            'A woman created a fake campany and sent small fake bills to big local Companies.
The companies paid bills without verifaction. she collect 2 million PKR rupes.
The bank notice unusual payments and told the police',  -- idea taken from  real story ,facebook and Google 120 millon 
                            'Medium',
                            'Open'
                            
);


----------------------------------------------------------------
--Inserting data in suspects( TABLE 2)
-- these are the suspects , in crime_sceen
--5 Rows for testing 
----------------------------------------------------------------

--1st Row ( yeh crime_scene one ki suspect h) mobile theif, lahore
INSERT INTO suspects(suspect_id,full_name, suspect_age, suspect_cnic_no, gender, attire, scar_mark, address)
                VALUES(
                        110,
                        'Nadeem Khan',
                        30,
                        '35202-9876543-1',
                        'Male',
                        'Black hoodie and white jeans',
                        'small tatto of a star on right hand',
                        'Street No 12 near gaddafi stadium, Lahore'      
                        
                );
                

--2nd Row suspect for house robbary hub chowki kilye
INSERT INTO suspects(suspect_id,full_name, suspect_age, suspect_cnic_no, gender, attire, scar_mark, address)
                VALUES(
                        220,
                        'Unknown', -- unknown name
                        NUll, -- unknown
                        NULL,
                        'Unknown',
                        'Dark Shalwar Kamiz and face mask',
                        'Deep cut on right hand seen in CCTV',
                        NULL
                        
                
    );
    

-- 3rd row   suspects(t2) for car theif in DMJ 
INSERT INTO suspects(suspect_id,full_name, suspect_age, suspect_cnic_no, gender, attire, scar_mark, address)
                VALUES(
                        330,
                        'Sawan Ali',
                        35,
                        '53202-1234567-3',
                        'Male',
                        'Blue Shalwar Kamiz',
                        'No visible marks, wear a mask',
                        'Ward no 10 near CNG, Dera Murad Jamali'
                        
                        
        );

--4th row suspect for Ustam m mobile shop robbary 
INSERT INTO suspects(suspect_id,full_name, suspect_age, suspect_cnic_no, gender, attire, scar_mark, address)
                VALUES(
                        440,
                        'Talib Khan',
                        22,
                        '53200-7654321-7',
                        'Male',
                        'Red Shirt and Green paint',
                        'Burn mark on left foot',
                        'Station road Usta Muhammad'
            );
                        
--5th row for BWP froud invoice case 
INSERT INTO suspects(suspect_id,full_name, suspect_age, suspect_cnic_no, gender, attire, scar_mark, address)
                VALUES(
                        550,
                        'Farhana Niaz',
                        39,
                        '32300-7654321-2',
                        'Female',
                        'Blue suit',
                        'Mole ( Black dot) near right eye',
                        'Sadar Puli , BWP'
        );
        

----------------------------------------------------------------
--Inserting data in Evidence( TABLE 3)
-- now this table links scenes and suspect ( connect kary ga )
--5 Rows for testing 
----------------------------------------------------------------              
                        
--1st row of evidence table 3, lahore case connect   
INSERT INTO evidence(evidence_id,  scene_id, suspect_id, evidence_type, storage_location, evidence_description, found_date)
                VALUES(
                        10,
                        100,
                        110,
                        'Digital Device ,Phone',
                        'Lahore Police station E10 Locker',
                        'The stolen mobile phone was found in the suspect pocket.',
                        TO_DATE('2025-10-15','YYYY-MM-DD')
                );
                        
           
--2nd row of evidence table 3, house robbary hub chowki case
INSERT INTO evidence(evidence_id,  scene_id, suspect_id, evidence_type, storage_location, evidence_description, found_date)
                VALUES(
                        20,
                        200,
                        220,
                        'Physical Evidence',
                        'Hub Chowki Forensic Lab',
                        'A small piece of a black mask found on the broken wall.
Pollice ( Forensics team) took a sample from it , to found who is the unkown thief.',
                        TO_DATE('2026-03-10','YYYY-MM-DD')
                        
);
         

--3rd row of evidence table 3, car theif DMJ case
INSERT INTO evidence(evidence_id,  scene_id, suspect_id, evidence_type, storage_location, evidence_description, found_date)
                VALUES(
                        30,
                        300,
                        330,
                        'CCTV footage',
                        'DMJ Sadar Police station E30 Locker (IT)',
                        'In CCTV footage ,clearly shows that suspect opening the car door with a master key.',
                        TO_DATE('2026-01-10','YYYY-MM-DD')
                        
);
                
--4Th row of evidence table 3, Usta M  Mobile shop case
INSERT INTO evidence(evidence_id,  scene_id, suspect_id, evidence_type, storage_location, evidence_description, found_date)
                VALUES(
                        40,
                        400,
                        440,
                        'Weapon',
                        'Usta M Police station E40 locker',
                        'Black 9mm Pistol (serial no XYZ-0101) recovered from suspect.',
                        TO_DATE('2024-11-09','YYYY-MM-DD')
);
--5th row of evidence table3, BWP froud Invoice case 
INSERT INTO evidence(evidence_id,  scene_id, suspect_id, evidence_type, storage_location, evidence_description, found_date)
                VALUES(
                        50,
                        500,
                        550,
                        'Document',
                        'Cyber Crime BWP office E50 loker',
                        'Fake printed invoices / bills and fake bank stamps and other documents were found in her office.',
                        TO_DATE('2026-02-14','YYYY-MM-DD')
                        
);        
     
----------------------------------------------------------------
--Inserting data in interviews TABLE 4)
-- suspect interviews , what the said . 
--5 adding Rows for testing 
----------------------------------------------------------------  
  
--1st row of interviews table 4 for lahore case scene_id 100    
--   scene date 2025-09-11,    evidence found date = 2025-10-15
INSERT INTO interviews(interview_id, suspect_id, scene_id, interview_date, interview_notes)
                 VALUES(
                        1,
                        110,
                        100,
                        TO_DATE('2025-10-16','YYYY-MM-DD'),
                        'I swear , I never want to do this . Three months without work my childern were crying from hunger at night.
I saw that phone in the bag and my mind just stoping working. I know it was wrong, but I am not a thief by nature.
Sir please give me one chance.'
);

--2nd row of interviews table 4, scene_id 200 Hub chowki House Robbary
--scene_date = 2026-03-04,   evidence found date = 2026-03-10
INSERT INTO interviews(interview_id, suspect_id, scene_id, interview_date, interview_notes)
                 VALUES( 
                        2,
                        220,
                        200,
                        TO_DATE('2026-03-11','YYYY-MM-DD'),
                        'Suspect is still not found. this statement is from house owner,
I saw a shadow near wall at 3 AM but i was too scared to go out or call police'
);

--3rd row of interviews table 4, scene_id 300 , DMJ case Car theif
--scene_date = 2025-12-29,  evidence found date = 2026-01-10
INSERT INTO interviews(interview_id, suspect_id, scene_id, interview_date, interview_notes)
                 VALUES(
                        3,
                        330,
                        300,
                        TO_DATE('2026-01-12','YYYY-MM-DD'),
                        'That CCTV Video proves nothing , look at carefully the face is not even clear.
I have prof that, On 29th December 20025 I was at my cousin Bilal Ahmed , wedding in Jafrabad,
there are 300 people  who saw me there. Check the photos, check mobile...etc'
       
);                   
              
--4td row of interviews table 4,scene id 400   Usta m case mobile shop robbary 
--scene_date = 2024-09-08,  evidence found date = 2024-11-09
INSERT INTO interviews(interview_id, suspect_id, scene_id, interview_date, interview_notes)
                 VALUES(
                        4,
                        440,
                        400,
                        TO_DATE('2024-11-13','YYYY-MM-DD'),
                        'Yes the pistol was mine, but I never wanted to hurt anyone. I lost all my money in a small business and had a big
debt. People were coming to my house every day and threatening my family. I was very scared and did not see any other option to get money.
I am very very sorry for what I did.'
);


--5td row of interviews table 4,scene id 500 invoice froud case BWP
--scene_date = 2025-12-06,  evidence found date = 2026-02-14
INSERT INTO interviews(interview_id, suspect_id, scene_id, interview_date, interview_notes)
                 VALUES(
                        5,
                        550,
                        500,
                        TO_DATE('2026-02-16','YYYY-MM-DD'),
                        'With all due respect , I think there has been a serious misunderstanding here. Every transaction I made was 
fully documented. these companies came to me , they signed the agreements they took the benfits and now when 
it is time to pay suddenly I am the criminal? I want my lawyer present. I will not say another word without my lawyer.'
);




--==========================================================================
--SECTION OPERATIONS :ALL SYSTEM OPERATIONS START FROM HERE..
--==========================================================================
--select * from crime_scene;
--select * from suspects;
--select * from evidence;
--select * from interviews;

--------------------------------------------------------------------------
--QUERY 1: SHOW ALL CASES WITH STATUS 
--------------------------------------------------------------------------
SELECT *
FROM crime_scene
ORDER BY scene_id;

        
--------------------------------------------------------------------------
--QUERY 2: SHOW only those cases that are still 'Open'.
--------------------------------------------------------------------------
SELECT *
FROM crime_scene
WHERE LOWER(case_status) = 'open'; -- for now skip it
--------------------------------------------------------------------------
--QUERY 3: SHOW only those cases that are still 'Open' and have high priority
--------------------------------------------------------------------------
SELECT *
FROM crime_scene
WHERE LOWER(case_status) = 'open' AND LOWER(priority_level) = 'high' ; -- for now skip it

--------------------------------------------------------------------------
--QUERY 4: JOIN  this query show which suspect is connect 
--or linked in whick crime using inner join 3 tables joined
--evidence , crime_scene, suspects 
-- just for testing purpose
--------------------------------------------------------------------------
SELECT 
        c.scene_location,
        c.crime_type,
        c.case_status,    --crime_scene table
        c.priority_level,
        
        s.full_name AS suspect_name,
        s.suspect_age,      --suspect table 
        s.suspect_cnic_no,
        
        e.evidence_type,
        e.storage_location, --evidence table
        e.evidence_description
FROM evidence e
JOIN 
    crime_scene c ON e.scene_id = c.scene_id
JOIN
    suspects s ON e.suspect_id = s.suspect_id
ORDER BY c.scene_id;
    
        
--------------------------------------------------------------------------
--QUERY 5: This query show all the data FULL details cases report all 4 tables
--evidence , crime_scene, suspects,interview
-- using left join 
--------------------------------------------------------------------------  
SELECT 
        --crime_scene
        c.scene_id,
        c.scene_location,
        c.crime_type,
        c.scene_date,
        c.officer_in_charge,
        c.case_status,
        c.priority_level,
        
        --suspect 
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
ORDER BY c.scene_id;
        

--=================================================================
--SMART SEARCH FEATURE
--This query searches for suspect ( specific ) using scare_mark
--attire,suspect_cnic, suspect_name . and provide all reacord
--=================================================================
-- Example search keyword: nade (change it to search something else)
SELECT 
        --crime_scene
        c.scene_id,
        c.scene_location,
        c.crime_type,
        c.scene_date,
        c.officer_in_charge,
        c.case_status,
        c.priority_level,
        --suspect 
        s.full_name AS suspect_name,
        s.suspect_age,
        s.suspect_cnic_no,
        s.address AS suspect_address,
        
        --evidance 
        e.evidence_type,
        e.found_date AS evidence_found_date,
         --interview
        i.interview_date
--        i.interview_notes
        
FROM crime_scene c
LEFT JOIN 
            evidence e ON e.scene_id = c.scene_id
LEFT JOIN 
            suspects s ON s.suspect_id = e.suspect_id
LEFT JOIN 
            interviews i ON i.scene_id = c.scene_id AND i.suspect_id = s.suspect_id
WHERE 
             LOWER(s.scar_mark) LIKE LOWER('%nade%')  --SUSPECT TABLE 2
        OR   LOWER(s.attire) LIKE LOWER('%nade%') --SUSPECT TABLE 2 
        OR    LOWER(s.full_name)  LIKE LOWER('%nade%') --SUSPECT TABLE 2
        OR    LOWER(s.suspect_cnic_no) LIKE LOWER('%nade%') --SUSPECT TABLE 2
ORDER BY c.scene_id ;


--------------------------------------------------------------------------
-- This feature only shows the statements , desccription , (lenghty data)
-- testing 
---------------------------------------------------------------------------
SELECT 
        c.scene_id,
        s.full_name,
        c.scene_description,
        e.evidence_description,
        i.interview_notes
FROM evidence e 
JOIN    
    crime_scene c ON c.scene_id = e.scene_id
JOIN 
    suspects s ON s.suspect_id = e.suspect_id
JOIN 
    interviews i ON i.scene_id = c.scene_id AND s.suspect_id = i.suspect_id
ORDER BY c.scene_id;

SELECT scene_id
FROM crime_scene;
