                                                       <---Customer Service Call Center Simulator--->

A comprehensive call center simulator built with Python, Flask, HTML, CSS, and SQLite.
This project allows users to manage incoming customer calls, prioritize urgent requests, and maintain detailed logs. It includes login/sign-up authentication and persistent storage using SQLite.

- Table of Contents:

1- Purpose
2- Features
3- Pages & Functionality

<-- Purpose-->
The purpose of this project is to simulate real-world call center operations.

It allows users to:
- Add new calls
- Manage call queues (normal & emergency)
- Attend calls and mark them as completed
- Place calls on hold
- View call history
- Use a professional, easy-to-use dashboard

This project is ideal for training, learning, and testing call handling strategies in a controlled environment.

<--Features-->

- Login & Sign-Up: User authentication system.
- Dashboard: Overview of calls waiting, attended, and on hold.
- Add Call: Form to add new customer calls with priority selection.
- Queue Page: Displays all waiting calls, separated by Normal and Emergency, sorted FCFS.
- Attended Page: Shows calls that have been attended. Mark calls as done or waiting.
- On Hold Page: Shows calls put on hold from attending, separate from queue.
- History Page: Complete log of attended calls with all details.
- Persistent Storage: SQLite database keeps data even after server restart.
- Responsive Design: Modern, blue-themed UI with cards, buttons, and active page highlighting.
  
<--Pages & Functionality-->

1. Login & Sign-Up
- Login: Existing users enter username and password.
- Sign-Up: New users create an account with username, email, and password.
- Session-based: Only logged-in users can access other pages.

2. Dashboard
- Displays counts of:
Normal Calls Waiting
Emergency Calls Waiting
Attended Calls
Shows "About Us" section with project description.
Cards have visual highlight and shadow for clarity.

3. Add Call
- Form to create a new call entry.
- Choose Normal or Emergency priority.
- Added calls appear in the Queue page.

4. Queue
- Shows all waiting calls.
- Emergency and Normal calls are separated.
- Sorted first-come, first-served (FCFS).
- Buttons to attend calls or put them on hold.

5. Attended
- Displays all calls currently being attended.
- Buttons for Done or Waiting with confirmation prompts.
- Calls marked Done move to History.
- Calls marked Waiting move to On Hold.

6. On Hold
- Shows calls temporarily on hold from attending.
- Can be resumed to attend or marked Done.
- Same styling as queue but distinct color shade.

7. History
- Complete log of all attended calls.
- Separated into Normal and Emergency for easy tracking.
- Calls stored persistently in SQLite.
