# gym-management-system
# Gym Membership Management System

A lightweight, interactive Command-Line Interface (CLI) application built with **Python** using **Object-Oriented Programming (OOP)** principles. This system allows gym administrators to seamlessly manage member records, prevent duplicate entries, search fluidly through multiple criteria, and remove members safely.

## 🚀 Features

- **Add Members**: Enrolls new gym members with an automatic default to `inactive` status if left blank.
- **Data Validation**: Prevents duplicate registrations by verifying the unique `Membership ID` beforehand.
- **Multi-Criteria Search**: Instantly look up members by their ID, First Name, or current Status (Active/Inactive).
- **Safe Record Removal**: Delete member profiles smoothly based on specific criteria with real-time feedback.
- **Clean UI**: Uses cross-platform terminal clearing commands to ensure a structured user experience.

## 🛠️ Tech Stack & Concepts Used

- **Language**: Python 3.x
- **Paradigm**: Object-Oriented Programming (Classes, Objects, Methods, and Attributes)
- **Data Structures**: Lists and conditional lookup flow
- **Modules**: `os` (for screen terminal control) and `time` (for user pacing feedback)

## 📂 Code Structure

- `Member` Class: Blueprint encapsulating member details (`first_name`, `last_name`, `member_id`, `status`) and the `display()` function.
- `add_member()` Function: Handles data ingestion and enforces status defaults.
- Main Control Loop: A robust `while True` statement processing administrator actions cleanly.

## 💻 How to Run the Project

1. Make sure you have **Python 3** installed on your system.
2. Clone this repository or download the script file:
   ```bash
   git clone https://github.com
   ```
3. Navigate to the project folder and run the script:
   ```bash
   python gym_management.py
   ```

## 📝 Future Roadmap

- [ ] Integrate a database file (`SQLite3` or JSON) for permanent data storage.
- [ ] Add a Graphical User Interface (GUI) using `Tkinter`.
- [ ] Implement data exporting capabilities (exporting member lists to Excel/CSV).
