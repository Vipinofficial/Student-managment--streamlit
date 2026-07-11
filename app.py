import streamlit as st
import json
import os

st.set_page_config(page_title="Student Management System",
                    page_icon=":guardsman:",
                      layout="wide")

st.title("Student Management System")
st.write("This is a simple student management system built with Streamlit.")

DATA_FILE = "data.json"

def load_students():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_students(students):
    with open(DATA_FILE, "w") as file:
        json.dump(students, file, indent=4)

students = load_students()

# ================
# Dashboard
# ================

st.header("Dashboard")

total_students = len(students)

if total_students > 0:
    marks_list = [student["marks"] for student in students]

    average_marks = sum(marks_list) / total_students
    highest_marks = max(marks_list)
    lowest_marks = min(marks_list)
else:
    average_marks = 0
    highest_marks = 0
    lowest_marks = 0

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Students", total_students)
col2.metric("Average Marks", round(average_marks, 2))
col3.metric("Highest Marks", highest_marks)
col4.metric("Lowest Marks", lowest_marks)

st.divider()

st.sidebar.title("Navigation")

menu = st.sidebar.radio("Choose an Option", ["Add Student",
                                             "View Students",
                                             "Search Student",
                                             "Update Student",
                                             "Delete Students"])

if menu == "Add Student":
    st.header("Add New Student")

    name = st.text_input("Enter Student Name")

    age = st.number_input(
        "Enter students Age",
        min_value=1,
        max_value=100,
        step=1
    )

    course = st.selectbox(
        "Select Course",
        [
            "Python",
            "Java",
            "Cpp",
            "AI"
        ]
    )

    marks = st.number_input(
        "Enter Student Marks",
        min_value=0,
        max_value=100,
        step=1
    )

    if st.button("Add Student"):

        if name.strip() == "":
            st.error("Please enter a valid student name.")
        else:
            student = {
                "name": name,
                "age": age,
                "course": course,
                "marks": marks
            }

          
            students.append(student)
            save_students(students)
            st.success(f"Student {name} added successfully!")

elif menu == "View Students":
    st.header("View Students")

    if len(students) == 0:
        st.warning("No Students Record Found. Please add students first.")

    else:
        st.dataframe(
            students,
            use_container_width=True
        )

elif menu == "Search Student":
    st.header("Search Student")

    search_name = st.text_input("Enter Student Name to Search")

    if search_name:

        found_students = []

        for student in students:

            if search_name.lower() in student["name"].lower():
                found_students.append(student)

        if len(found_students) > 0:
            st.success(
                f"{len(found_students)} Student(s) Found"
            )
            st.dataframe(
                found_students,
                use_container_width=True
            )

        else:
            st.error("No Student Found with that name.")

elif menu == "Update Student": 
    st.header("Update Student")

    if len(students) == 0:
        st.warning("No Students Record Found. Please add students first.")

    else:
        student_names = [student["name"] for student in students]

        selected_name = st.selectbox("select Student to Update", student_names)

        selected_index = student_names.index(selected_name)

        selected_student = students[selected_index]


        new_name = st.text_input("Enter New Name", value=selected_name)

        new_age = st.number_input(
            "Enter New Age",
            min_value=1,
            max_value=100,
            step=1,
            value=selected_student["age"])
        
        courses = ["Python", "Java", "Cpp", "AI"]
        courses_index = courses.index(selected_student["course"])
        new_course = st.selectbox("Select New Course", courses, index=courses_index)

        new_marks = st.number_input(
            "Enter New Marks",
            min_value=0,
            max_value=100,
            step=1,
            value=selected_student["marks"]
        )

        if st.button("Update Student"):

            if new_name.strip() == "":
                st.error("Please enter a valid student name.")
            else:
                updated_student = {
                    "name": new_name,
                    "age": new_age,
                    "course": new_course,
                    "marks": new_marks
                }

                students[selected_index] = updated_student
                save_students(students)
                st.success(f"Student {new_name} updated successfully!")

elif menu == "Delete Students":
    st.header("Delete Students")

    if len(students)==0:
        st.warning("No Students Record Found. Please add students first.")
    else:
        student_names = [student["name"] for student in students]

        selected_name = st.selectbox("Select Student to Delete", student_names)

        if st.button("Delete Student"):
            selected_index = student_names.index(selected_name)

            deleted_student = students.pop(selected_index)

            save_students(students)
            st.success(f"Student{deleted_student['name']}deleted successfully!")
            st.rerun()