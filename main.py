
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Student Grade Calculator", page_icon="🎓")

st.title("🎓 Student Grade Calculator")
st.write("Enter student details and marks to calculate the final grade.")

st.divider()

# Student details
name = st.text_input("Enter Student Name")
batch = st.text_input("Enter the Batch Number")

st.subheader("Enter Subject Marks")

python = st.number_input("Python Marks (cut-off = 35)", min_value=0, max_value=100, value=0)
sql = st.number_input("SQL Marks (cut-off = 35)", min_value=0, max_value=100, value=0)
statistics = st.number_input("Statistics Marks (cut-off = 35)", min_value=0, max_value=100, value=0)
excel = st.number_input("Excel Marks (cut-off = 35)", min_value=0, max_value=100, value=0)
power_bi = st.number_input("Power BI Marks (cut-off = 35)", min_value=0, max_value=100, value=0)

# Calculate button
st.markdown("""
<style>
.stButton > button {
    background-color: black;
    color: white;
}
.stButton > button:hover {
    background-color: #333333;
    color: white;
}
</style>
""", unsafe_allow_html=True)


if st.button("Calculate Grade"):

    if name.strip() == "":
        st.warning("Please enter student name.")

    elif batch.strip() == "":
        st.warning("Please enter batch number.")

    else:
        total = python + sql + statistics + excel + power_bi
        average = total / 5

        # Subject-wise cut-off validation
        marks = [python, sql, statistics, excel, power_bi]

        if any(mark < 35 for mark in marks):
            grade = "F"
            result = "Failed - Below Subject Cut-off"
            st.snow()

        elif average >= 90:
            grade = "A"
            result = "Excellent"
            st.balloons()

        elif average >= 80:
            grade = "B"
            result = "Very Good"

        elif average >= 70:
            grade = "C"
            result = "Good"

        elif average >= 60:
            grade = "D"
            result = "Average"

        else:
            grade = "F"
            result = "Needs Improvement"
            st.snow()

        st.divider()
        st.subheader("📊 Student Result")

        st.write("Student Name:", name)
        st.write("Batch Number:", batch)

        st.metric("Total Marks", str(total) + " / 500")
        st.metric("Percentage", str(round(average, 2)) + "%")

        if grade == "F":
            st.error("Grade: " + grade)
        else:
            st.success("Grade: " + grade)

        st.info("Performance: " + result)

        # Line Chart
        st.subheader("📈 Subject-wise Performance")

        marks_data = pd.DataFrame({
            "Marks": [python, sql, statistics, excel, power_bi]
        }, index=["Python", "SQL", "Statistics", "Excel", "Power BI"])

        st.line_chart(marks_data)
