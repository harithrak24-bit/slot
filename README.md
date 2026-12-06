# Ex03 Time Table
## Date:

## AIM
To write a html webpage page to display your slot timetable.

## ALGORITHM
### STEP 1
Create a Django-admin Interface.

### STEP 2
Create a static folder and inert HTML code.

### STEP 3
Create a simple table using ```<table>``` tag in html.

### STEP 4
Add header row using ```<th>``` tag.

### STEP 5
Add your timetable using ```<td>``` tag.

### STEP 6
Execute the program using runserver command.

## PROGRAM

<!DOCTYPE html>
<html>
<head>
    <title>Slot Timetable</title>
    <style>
        table { border-collapse: collapse; width: 80%; margin: 20px auto; }
        th, td { border: 1px solid black; padding: 8px; text-align: center; }
        th { background-color: #4CAF50; color: white; }
    </style>
</head>
<body>
    <h2 style="text-align:center;">My Slot Timetable</h2>
    <table>
        <tr>
            <th>Day</th>
            <th>Start Time</th>
            <th>End Time</th>
            <th>Subject</th>
            <th>Faculty</th>
        </tr>
        {% for s in slots %}
        <tr>
            <td>{{ s.day }}</td>
            <td>{{ s.start_time }}</td>
            <td>{{ s.end_time }}</td>
            <td>{{ s.subject_name }}</td>
            <td>{{ s.faculty_name }}</td>
        </tr>
        {% empty %}
        <tr><td colspan="5">No records found</td></tr>
        {% endfor %}
    </table>
</body>
</html>

## OUTPUT

<img width="1920" height="1080" alt="Screenshot (54)" src="https://github.com/user-attachments/assets/ab1ad32b-0193-4a51-93d3-18e1650bb4df" />

<img width="937" height="421" alt="Screenshot 2026-12-06 121240" src="https://github.com/user-attachments/assets/77e84bac-73d2-4142-b1b4-44f7346078f4" />


## RESULT
The program for creating slot timetable using basic HTML tags is executed successfully.
