# 🏫 College Event Manager

A modern **Streamlit-based college event management system** that allows students to discover and register for college events while enabling organizers to manage clubs, events, event posters, registration details, and volunteers from a single dashboard.

## ✨ Features

### 👨‍🎓 Student Portal

* View upcoming college events
* Filter events by club
* View event details such as:

  * Event title
  * Venue
  * Event date
  * Registration deadline
  * Organizing club
  * Club leader and office bearers
  * Chief guest
* View event posters
* Download event PDFs
* Access external registration links
* See the number of days remaining until an event
* Register for events
* Register as a volunteer
* Prevent duplicate registration using roll number

### 🧑‍💼 Organizer Dashboard

* Create and manage college clubs
* Store club leader and office bearer information
* Add chief guest details
* Create events
* Assign events to clubs
* Upload event posters
* Upload event PDFs
* Add external registration links
* View event registrations
* Filter registrations by club and event
* Identify volunteers
* Download registration data as CSV

### 🗄️ Database

The application uses **SQLite** for local data storage.

The database contains separate tables for:

* Clubs
* Events
* Registrations

Relationships are maintained between clubs and events, while duplicate registrations for the same event and roll number are prevented.

## 🛠️ Technologies Used

| Technology       | Purpose                                     |
| ---------------- | ------------------------------------------- |
| Python           | Application development                     |
| Streamlit        | Web application framework                   |
| SQLite           | Database management                         |
| Pandas           | Data processing and registration management |
| Requests         | Fetching Lottie animations                  |
| Streamlit-Lottie | Interactive animations                      |
| HTML/CSS         | UI customization                            |

## 📂 Project Structure

```text
college-event-manager/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── uploads/
    └── .gitkeep
```

> The SQLite database and uploaded user files are intentionally excluded from version control.

## 🚀 Getting Started

### Prerequisites

Install **Python 3.9 or later** and make sure `pip` is available.

### 1. Clone the repository

```bash
git clone https://github.com/vishaal-hariharan/college-event-manager.git
```

### 2. Navigate to the project

```bash
cd college-event-manager
```

### 3. Create a virtual environment

Windows:

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔄 Application Workflow

```text
                    College Event Manager
                            │
              ┌─────────────┴─────────────┐
              │                           │
           Student                    Organizer
              │                           │
       View Upcoming Events        Manage Clubs
              │                           │
       Filter by Club              Create Events
              │                           │
       View Event Details          Upload Poster/PDF
              │                           │
          Register                View Registrations
              │                           │
       Volunteer Option            Download CSV
              │
        SQLite Database
```

## 🗃️ Data Model

The application uses three main database entities:

### Clubs

Stores:

* Club ID
* Club name
* Leader
* Office bearers
* Chief guest

### Events

Stores:

* Event ID
* Title
* Description
* Venue
* Event date
* Registration deadline
* Club
* Poster
* Event PDF
* Registration link

### Registrations

Stores:

* Registration ID
* Event ID
* Student name
* Roll number
* Department
* Phone
* Email
* Volunteer status
* Registration timestamp

## 🎯 Project Objective

The goal of this project is to provide a centralized platform for managing college events and simplifying communication between **students, clubs, and event organizers**.

Instead of relying on separate posters, messages, spreadsheets, and manual registration processes, the application brings event discovery, registration, and organizer management into one system.

## 🔮 Future Improvements

* Student authentication and organizer login
* Email notifications for registered students
* Event reminders
* QR-code based event registration
* Attendance tracking
* Admin dashboard with analytics
* Cloud database integration
* Cloud storage for posters and event documents
* Deployment for college-wide access
* Role-based access control

## 👨‍💻 Author

**Vishaal Hariharan**

GitHub: https://github.com/vishaal-hariharan

## 📄 License

This project is developed for educational and academic purposes.
