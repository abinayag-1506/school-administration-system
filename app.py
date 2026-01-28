import streamlit as st
import mysql.connector
from datetime import date
from streamlit_option_menu import option_menu
import pandas as pd


con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="abi2004",
    database="school_admin_db")
cur = con.cursor()



# --- login logic ---
def login_user(username, password):
    qry = "select * from users where username=%s and password=%s"
    values = (username, password)
    cur.execute(qry, values)
    return cur.fetchone()

# ================================================
# STUDENT_FUNCTIONS (signup, login ,update ,delete)
# ================================================
def add_students(data):
    qry = "insert into students (student_name, dob, gender, class, section, mobile_number)values (%s, %s, %s, %s, %s, %s)"
    cur.execute(qry, data)
    con.commit()


def view_students():
    qry = "select * from students"
    cur.execute(qry)
    return cur.fetchall()


def update_students(student_id, data):
    qry = "update students set student_name=%s, dob=%s, gender=%s, class=%s, section=%s, mobile_number=%s where id=%s"
    cur.execute(qry, (*data, student_id))
    con.commit()


def delete_students(student_id):
    qry = "delete from students where id=%s"
    cur.execute(qry, (student_id,))
    con.commit()



#**********************
# fees def function
#**********************

def add_fees(data):
    qry = """
    insert into fees (amount, paid_date, status)
    values (%s, %s, %s)
    """
    cur.execute(qry, data)
    con.commit()



# ==================
# EXTRA CURRICULAR
# ==================
def sports_team(data):
    qry = """
    insert into sports_team (student_name, gender, age, phone_number)
    values (%s, %s, %s, %s)
    """
    cur.execute(qry, data)
    con.commit()


def Drawing_team (data):
    qry = """
    insert into Drawing_team (student_name, gender, age, phone_number)
    values (%s, %s, %s, %s)
    """
    cur.execute(qry, data)
    con.commit() 

def  Music_team(data):
    qry = """
    insert into Music_team (student_name, gender, age, phone_number)
    values (%s, %s, %s, %s)
    """
    cur.execute(qry, data)
    con.commit() 


def  Yoga_team(data):
    qry = """
    insert into Yoga_team (student_name, gender, age, phone_number)
    values (%s, %s, %s, %s)
    """
    cur.execute(qry, data)
    con.commit() 




# ==========================================================================================================================================
# login and logout & sidebar
# ==========================================================================================================================================
menu = None
# --- login page ---
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

if not st.session_state["logged_in"]:
    st.markdown("<h1 style='text-align:center;'>School Admin Login</h1>", unsafe_allow_html=True)

    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submit = st.form_submit_button("Login")

        if submit:
            if login_user(username, password):
                st.session_state["logged_in"] = True
                st.success("Login Successful")
                st.rerun()
            else:
                st.error("Invalid Username or Password")

# --- side bar & logout ---
else:
    with st.sidebar:
        st.image("images/side_bar.jpg")
        st.title("School Admin")
        
        if st.button("Logout"):
            st.session_state["logged_in"] = False
            st.rerun()

        menu = option_menu(
        menu_title="Main Menu",
        options=["Dashboard", "Students", "Fees", "Extra curricular activity"],
        icons=["speedometer", "people", "cash", "people"],
        menu_icon="cast",
        default_index=0
    )
        
if menu == "Dashboard":
    st.title("SCHOOL ADMINISTRATION")
    st.image("images/school_front_image.jpeg")
    st.subheader("St.Joseph High School")

    st.write(
        "St.Joseph High School is a modern educational institution that focuses "
        "on providing quality business education through structured academic programs, "
        "professional training, and practical learning experiences.")

    st.info("Contact : +4428175015 | Mail : stjosephsms@gmail.com")

# (dashbord con) END===============================================================================


# (students conditions (add, view ,update ,delete)) START===============================================================================
elif menu == "Students":
    selected = option_menu(
    menu_title=None, 
    options=["Add", "View", "Update", "Delete"], 
    icons=["person-plus", "eye", "pencil", "trash"], 
    default_index=0, 
    orientation="horizontal"
)

    if selected == "Add": 
        

        col1, col2, col3, col4 = st.columns(4)
        
        name = col1.text_input("Student Name")
        dob = col2.date_input("Date of Birth",date(2000,1,1))
        gender = col3.radio("Gender", ["Male", "Female"])
        cls = col4.radio("Class", ["11th STD", "12th STD"])
        
        section = st.selectbox("Group", [" ","Biology with Maths", "Accontancy with Bussiness maths", "Commerce with Computer application", "Pure science"])
        phone = st.text_input("Mobile number",max_chars=10)

        if st.button("Add"):
            add_students((name, dob, gender, cls, section, phone))
            st.success("Student added successfully")

    elif selected == "View":
        st.subheader("Student Info")

        data = pd.DataFrame(view_students(),columns=["ID","Name","DOB","Gender","Class","Section","Phone"] )
        st.dataframe(data)
        
    elif selected == "Update":
        st.subheader("Update Student")
    

        id = st.number_input("Enter Student Id", step=1)

        col1, col2, col3, col4 = st.columns(4)
        name = col1.text_input("Student Name")
        dob = col2.date_input("Date of Birth",date(2000,1,1))
        gender = col3.radio("Gender", ["Male", "Female"])
        cls = col4.radio("Class", ["11th STD", "12th STD"])
        section = st.selectbox("Group", [" ","Biology with Maths", "Accontancy with Bussiness maths", "Commerce with Computer application", "Pure science"])
        phone = st.number_input("mobile number",max_value=9999999999)
        
        if st.button("Update"):
            update_students(id, (name, dob, gender, cls, section, phone))
            st.success("Student updated successfully")
           

    elif selected == "Delete":
        st.subheader("Delete Student")
        

        id = st.number_input("enter student id number", step=1)
        confirm = st.checkbox("confirm to delete this student")

        if st.button("Delete") and confirm:
            delete_students(id)
            st.success("Student ID deleted successfully")


# (students conditions (add, view ,update ,delete)) END=============================================================================



#==================
# FEES
# ==================
elif menu == "Fees":
    st.image("images/fees structure.jpeg")
    amount = st.number_input("Amount", min_value=0)
    paid_date = st.date_input("Paid Date", date.today())
    status = st.selectbox("Status", ["Paid", "Unpaid"])

    if st.button("Submit Fees"):
        add_fees((amount, paid_date, status))
        st.success("Fees recorded")


#****************************
# extra curricular condition
#****************************


elif menu == "Extra curricular activity":
    activity = option_menu(
    menu_title=None, 
    options=["Sports", "Drawing", "Music", "Yoga"], 
    icons=["dribbble", "brush", "music-note-beamed", "heart-pulse"],
    orientation="horizontal") 

    if activity == "Sports":
        st.image(" images/sports image.jpeg")
        student_name = st.text_input("Student Name")
        gender = st.selectbox("Gender", ["Male", "Female"])
        age = st.number_input("Age", min_value=5, max_value=25)
        phone_number = st.text_input("Mobile Number",max_chars=10)

        if st.button("Join Sports class"):
            sports_team((student_name, gender, age, phone_number))
            st.success("Added to sports team")


    elif  activity == "Drawing":
     st.image("images/drawing image.jpeg")
     student_name = st.text_input("Student Name")
     gender = st.selectbox("Gender", ["Male", "Female"])
     age = st.number_input("Age", min_value=5, max_value=25)
     phone_number = st.text_input("Mobile Number")

     
     if st.button("Join drawing class"):
            sports_team((student_name, gender, age, phone_number))
            st.success("Added to dance team")


    elif  activity == "Music":
     st.image("images/music image.jpeg")
     student_name = st.text_input("Student Name")
     gender = st.selectbox("Gender", ["Male", "Female"])
     age = st.number_input("Age", min_value=5, max_value=25)
     phone_number = st.text_input("Mobile Number")
     
     if st.button("Join music class"):
            sports_team((student_name, gender, age, phone_number))
            st.success("Added to music team")
        
    
    elif  activity == "Yoga":
     st.image("images/yoga image.jpeg")
     student_name = st.text_input("Student Name")
     gender = st.selectbox("Gender", ["Male", "Female"])
     age = st.number_input("Age", min_value=5, max_value=25)
     phone_number = st.text_input("Mobile Number")
     
     if st.button("Join yoga class"):
            sports_team((student_name, gender, age, phone_number))
            st.success("Added to yoga team")



         

     
                     
               

                     

            




































































































































































































































































































































































































































































































































# import streamlit as st
# import mysql.connector
# from datetime import date
# from streamlit_option_menu import option_menu

# # ==================
# # DATABASE CONNECTION
# # ==================
# con = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="abi2004",
#     database="school_admin_db"
# )
# cur = con.cursor()

# # ==================
# # STUDENT FUNCTIONS
# # ==================
# def add_student(data):
#     qry = """
#     INSERT INTO students (name, dob, gender, class, section, phone)
#     VALUES (%s, %s, %s, %s, %s, %s)
#     """
#     cur.execute(qry, data)
#     con.commit()


# def student_view():
#     cur.execute("SELECT * FROM students")
#     return cur.fetchall()


# def update_student(student_id, data):
#     qry = """
#     UPDATE students
#     SET name=%s, dob=%s, gender=%s, class=%s, section=%s, phone=%s
#     WHERE id=%s
#     """
#     cur.execute(qry, (*data, student_id))
#     con.commit()


# def delete_student(student_id):
#     cur.execute("DELETE FROM students WHERE id=%s", (student_id,))
#     con.commit()

# # ==================
# # FEES FUNCTIONS
# # ==================
# def add_fees(data):
#     qry = """
#     INSERT INTO fees (amount, paid_date, status)
#     VALUES (%s, %s, %s)
#     """
#     cur.execute(qry, data)
#     con.commit()

# # ==================
# # EXTRA CURRICULAR
# # ==================
# def sports_team(data):
#     qry = """
#     INSERT INTO sports_team (student_name, gender, age, phone_number)
#     VALUES (%s, %s, %s, %s)
#     """
#     cur.execute(qry, data)
#     con.commit()

# # ==================
# # SIDEBAR
# # ==================
# with st.sidebar:
#     st.header("School Admin")
#     sidebar = option_menu(
#         "Main Menu",
#         ["Dashboard", "Students", "Fees", "Extra curricular Activities"]
#     )

# # ==================
# # DASHBOARD
# # ==================
# if sidebar == "Dashboard":
#     st.title("SCHOOL ADMINISTRATION")
#     st.write("St. Joseph High School management system")

# # ==================
# # STUDENTS
# # ==================
# elif sidebar == "Students":
#     selected = option_menu(
#         "Students",
#         ["Add Student", "Student Info", "Update Student", "Delete Student"]
#     )

#     if selected == "Add Student":
#         name = st.text_input("Student Name")
#         dob = st.date_input("Date of Birth", date(2000, 1, 1))
#         gender = st.radio("Gender", ["Male", "Female"])
#         cls = st.selectbox("Class", ["11th STD", "12th STD"])
#         section = st.selectbox("Section", ["A", "B", "C", "D"])
#         phone = st.text_input("Mobile Number")

#         if st.button("Add Student"):
#              add_student((name, dob, gender, cls, section, phone))
#                 st.success("Student added successfully")
               

#         elif selected == "Student Info":
#         for i in student_view():
#             st.write(s)



# elif selected == "Update Student":
#         sid = st.number_input("Student ID", step=1)
#         name = st.text_input("Student Name")
#         dob = st.date_input("Date of Birth", date(2000, 1, 1))
#         gender = st.radio("Gender", ["Male", "Female"])
#         cls = st.selectbox("Class", ["11th STD", "12th STD"])
#         section = st.selectbox("Section", ["A", "B", "C", "D"])
#         phone = st.text_input("Mobile Number")



#         if st.button("Update"):
#             update_student(sid, (name, dob, gender, cls, section, phone))
#             st.success("Student updated")

#  elif selected == "Delete Student":
#         sid = st.number_input("Student ID", step=1)


#         if st.button("Delete"):
#             delete_student(sid)
#             st.success("Student deleted")

# # ==================
# # FEES
# # ==================
# elif sidebar == "Fees":
#     amount = st.number_input("Amount", min_value=0)
#     paid_date = st.date_input("Paid Date", date.today())
#     status = st.selectbox("Status", ["Paid", "Unpaid"])

#     if st.button("Submit Fees"):
#         add_fees((amount, paid_date, status))
#         st.success("Fees recorded")

# # ==================
# # EXTRA CURRICULAR
# # ==================
# elif sidebar == "Extra curricular Activities":
#     activity = option_menu(
#         "Activities",
#         ["Sports", "Dancing", "Music", "Yoga"]
#     )

#     if activity == "Sports":
#         student_name = st.text_input("Student Name")
#         gender = st.selectbox("Gender", ["Male", "Female"])
#         age = st.number_input("Age", min_value=5, max_value=25)
#         phone_number = st.text_input("Mobile Number")

#         if st.button("Join Sports"):
#             sports_team((student_name, gender, age, phone_number))
#             st.success("Added to sports team")



