# Job Application Tracker

A full-stack Django web application designed to help job seekers track and manage their job applications in one place.

---

## 🚀 Features

* **Home Dashboard Summary**: Displays real-time status counts for Total Applications, Applied, Interview, Offer, Accepted, and Rejected.
* **Full CRUD Functionality**:
  * **Create**: Add new job applications with custom validation.
  * **Read**: View all applications in a responsive Bootstrap table with status badges.
  * **Update**: Edit existing application details.
  * **Delete**: Remove applications with a confirmation prompt.
  * **Detail View**: View full detailed information for a specific application.
* **Custom Middleware**: `RequestLoggerMiddleware` logs HTTP method, requested URL, and current timestamp to the terminal for every request.
* **Validation**:
  * Required fields validation.
  * Salary non-negative constraint.
  * Deadline date cannot be earlier than application date.
  * Notes limit up to 500 characters.

---

## 🛠️ Tech Stack

* **Backend**: Python, Django
* **Frontend**: HTML5, CSS3, Bootstrap 5
* **Database**: SQLite3

---

## ⚙️ Setup & Installation Instructions

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/smsudipto/django-job-application-tracker.git](https://github.com/smsudipto/django-job-application-tracker.git)
   cd django-job-application-tracker
