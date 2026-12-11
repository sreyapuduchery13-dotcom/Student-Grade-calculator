# Student-Grade-Calculator-using-Streamlit

Teachers and students often struggle to calculate results manually, which takes time and can lead to errors in totals, percentages and grades. Checking the minimum passing marks for each subject and understanding subject-wise performance is also difficult when done by hand. The objective of this project is to develop a Student Grade Calculator using Python and Streamlit that automates result calculation through a simple, interactive web application.

The application is built with Python, Streamlit, Pandas, HTML and CSS. It accepts a student's name and batch number along with marks for five subjects: Python, SQL, Statistics, Excel and Power BI. Each mark can be entered between 0 and 100, and the app checks that the name and batch number are filled in before it calculates anything. It then works out the total marks out of 500 and the average percentage.

A minimum cut-off of 35 marks is applied to every subject. If any subject is below the cut-off, the student receives grade F with the message "Failed - Below Subject Cut-off". Otherwise the grade depends on the percentage: 90% and above is grade A (Excellent), 80% to below 90% is B (Very Good), 70% to below 80% is C (Good), 60% to below 70% is D (Average), and anything below 60% is F (Needs Improvement). Balloons are shown for grade A and snow for a fail.

The results page displays the student's name, batch number, total marks, percentage, grade and performance message, followed by a line chart of subject-wise marks that makes weaker subjects easy to spot. For example, marks of 95, 86, 90, 85 and 95 give a total of 451 out of 500, a percentage of 90.2%, and grade A with Excellent performance.

To run the project, install the required libraries with `pip install streamlit pandas` and start the app with `streamlit run main.py`. In the future, the project can be extended to save student records in a database or Excel file, upload marks for a whole batch at once, and download each student's report card as a PDF.

Developed by Meka Sreya Reddy, Innomatics Research Labs, Batch 586.
