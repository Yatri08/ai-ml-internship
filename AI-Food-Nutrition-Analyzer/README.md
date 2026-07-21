# 🍎 AI Food Nutrition Analyzer

An AI-powered web application that analyzes the nutritional values of food items based on user input.

## 🚀 Features

- 🔍 Search food by name
- ⚖️ Calculate nutrition based on quantity
- 🔥 Shows Calories, Protein, Carbohydrates, and Fat
- 🌐 React frontend
- ⚡ FastAPI backend
- 🔗 REST API integration using Axios
- 📱 Responsive user interface

## 🛠️ Tech Stack

### Frontend
- React.js
- Vite
- Axios
- CSS

### Backend
- Python
- FastAPI
- Uvicorn
- Pandas

## 📂 Project Structure

```text
AI-Food-Nutrition-Analyzer/
│
├── backend/
│   ├── app.py
│   ├── nutrition.py
│   ├── matching.py
│   ├── foods.csv
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
└── README.md
```

## ▶️ How to Run

### Backend

```bash
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
uvicorn app:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## 📸 Screenshots

(Add screenshots after improving the UI.)

## 🔮 Future Improvements

- Food image recognition
- Nutrition charts
- Search history
- Database integration
- AI recommendations
- PDF report generation

## 👨‍💻 Author

**Yatri Joshi**