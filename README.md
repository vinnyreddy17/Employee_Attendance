## API for simple employee attendance system

It helps to register, login, punch-in, punch-out, fetching working-hours of an employee

## Tech Stack

- **Backend:** Django
- **Database:** SQLite(default)

## How to run this project

git clone https://github.com/vinnyreddy17/Employee_Attendance.git
<br>
python manage.py runserver

## Testing APIEndpoints

## LOGIN API
  POST http://127.0.0.1:8000/api/login/
  <br>
  JSON
  {
    "username" : "pandu_123",
    "password" : "pandu123"
  }

## PUNCH-IN API
   POST http://127.0.0.1:8000/api/punch-in/
  <br>
   JSON
   {
     "user_id" : 3
    }

## PUNCH-OUT API
  POST http://127.0.0.1:8000/api/punch-out/
  <br>
  JSON
  {
    "user_id" : 3
  }

## ATTENDANCE REPORT API
  GET http://127.0.0.1:8000/api/report/3/
  
  

