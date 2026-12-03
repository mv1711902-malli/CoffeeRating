# ☕ Coffee Rating Application

## 📌 Project Description
The Coffee Rating Application is a web-based project that allows users to view different coffee items and vote for their favourite coffee. The application automatically updates vote counts and stores them in an SQLite database.

## 🚀 Features
- Display different coffee items.
- Vote for your favourite coffee.
- Automatically update vote counts.
- Store voting details in an SQLite database.
- Retrieve previously saved vote counts.
- User-friendly and responsive interface.

## 🛠️ Technologies Used
- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python Flask
- **Database:** SQLite
- **Code Editor:** Visual Studio Code

## 📂 Project Structure

```text
CoffeeRatingApp/
│
├── app.py
├── requirements.txt
├── coffee.db
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project

Open the project folder in Visual Studio Code.

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
python app.py
```

### Step 5: Open in Browser

Visit:

```text
http://127.0.0.1:5000/
```

## 💻 How It Works

1. The application displays available coffee items.
2. Users select their favourite coffee.
3. Clicking the Vote Now button submits a vote.
4. Python Flask processes the voting request.
5. SQLite stores the updated vote count.
6. JavaScript displays the updated count without refreshing the page.

## 🗄️ Database Details

**Database Name:** coffee.db

**Table Name:** coffee

| Column | Description |
|---|---|
| id | Unique coffee ID |
| name | Coffee name |
| votes | Total votes |

## 🎯 Project Objective

The main objective of this project is to develop a simple coffee voting application using frontend technologies, Python Flask, and SQLite database integration.

## 🔮 Future Enhancements
- User login and registration.
- One vote per user.
- Admin dashboard.
- Coffee search and filtering.
- Voting statistics and charts.

## 👨‍💻 Author
**Nagamallikarjuna Veeramreddy**

## 📜 License
This project is created for educational purposes.
