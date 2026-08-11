# 🛡️ Spam Link Detection Website

A machine-learning-based web application that analyzes URLs and predicts whether a link is **SAFE** or **SPAM**.

The application is built using **Python, Flask, Pandas, and Scikit-learn** with a **Multinomial Naive Bayes** machine learning model.

---

## 🚀 Features

* 🔗 URL / Link detection
* 🛡️ SAFE or SPAM prediction
* 📊 Prediction confidence score
* 🤖 Machine Learning based classification
* 🌐 Flask web application
* 📱 Responsive web interface
* ⚡ Simple and fast URL analysis
* 🎨 Clean dark-themed UI
* 📂 CSV-based training dataset

---

## 🧠 How It Works

The application follows these basic steps:

```text
User enters URL
       ↓
Flask receives the URL
       ↓
CountVectorizer converts URL into numerical features
       ↓
Multinomial Naive Bayes Model
       ↓
Prediction
       ↓
SAFE / SPAM
       ↓
Confidence Score
```

The model is trained using the URLs available in `dataset.csv`.

---

## 🛠️ Technologies Used

| Technology      | Purpose                    |
| --------------- | -------------------------- |
| Python          | Backend & Machine Learning |
| Flask           | Web Framework              |
| Pandas          | Dataset Processing         |
| NumPy           | Numerical Operations       |
| Scikit-learn    | Machine Learning           |
| CountVectorizer | Text Feature Extraction    |
| MultinomialNB   | Classification Model       |
| HTML5           | Frontend Structure         |
| CSS3            | Frontend Styling           |
| JavaScript      | Client-side functionality  |
| Gunicorn        | Production Server          |

---

## 📂 Project Structure

```text
Spam-Link-Detection-Website/
│
├── app.py
├── dataset.csv
├── requirements.txt
├── vercel.json
│
├── static/
│   ├── script.js
│   └── style.css
│
├── templates/
│   └── index.html
│
└── README.md
```

---

## 📄 File Description

### `app.py`

The main Flask application.

It:

* Loads the dataset
* Separates URLs and labels
* Converts URLs into numerical features
* Trains the Multinomial Naive Bayes model
* Accepts user-submitted URLs
* Predicts SAFE or SPAM
* Calculates prediction confidence
* Renders the result on the webpage

---

### `dataset.csv`

Contains the training data used by the machine learning model.

The dataset contains two important columns:

```text
url
label
```

Example:

```text
url,label
https://example.com,SAFE
https://example.com/free-gift,SPAM
```

> Make sure your actual dataset uses the same column names expected by `app.py`.

---

### `templates/index.html`

Contains the frontend structure of the application.

It includes:

* URL input field
* Check Link button
* SAFE result display
* SPAM result display
* Confidence percentage

---

### `static/style.css`

Controls the visual appearance of the application, including:

* Dark theme
* Container
* Input field
* Buttons
* SAFE result styling
* SPAM result styling
* Responsive layout

---

### `static/script.js`

Contains client-side JavaScript for link checking and UI interaction.

---

### `requirements.txt`

Contains the Python dependencies required to run the application.

```text
Flask
pandas
scikit-learn
numpy
gunicorn
```

---

## 💻 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Spam-Link-Detection-Website.git
```

### 2. Open the Project

```bash
cd Spam-Link-Detection-Website
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### macOS / Linux

```bash
source venv/bin/activate
```

---

## 📦 Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

Run:

```bash
python app.py
```

You should see Flask starting the application.

Open your browser and visit:

```text
http://127.0.0.1:5000
```

---

## 🔍 How to Use

1. Open the application.
2. Enter a URL in the input field.
3. Click **Check Link**.
4. The application analyzes the URL.
5. The prediction is displayed as:

   * 🟢 **SAFE LINK**
   * 🔴 **SPAM LINK**
6. The confidence percentage is also displayed.

---

## 📊 Machine Learning Model

This project uses:

### CountVectorizer

`CountVectorizer` converts the URL text into numerical features that can be processed by the machine learning model.

### Multinomial Naive Bayes

The **Multinomial Naive Bayes** classifier is trained using the vectorized URL dataset.

The model then predicts the label of a newly entered URL.

---

## 📈 Prediction Output

The application provides two possible results:

### 🟢 SAFE LINK

The model predicts that the submitted URL belongs to the safe category.

Example:

```text
🟢 SAFE LINK

Confidence: 94.52%
```

### 🔴 SPAM LINK

The model predicts that the submitted URL belongs to the spam category.

Example:

```text
🔴 SPAM LINK

Confidence: 97.31%
```

---

## ⚠️ Important Note

This project is an **educational machine-learning demonstration** and should not be treated as a complete cybersecurity solution.

A URL classified as SAFE is not guaranteed to be completely safe, and a SPAM prediction may not always be correct.

For a production-level security system, additional techniques such as:

* URL reputation databases
* Domain analysis
* DNS information
* SSL certificate validation
* Phishing detection
* Feature engineering
* Real-time threat intelligence
* Advanced ML models

would be recommended.

---

## 🔮 Future Improvements

The project can be enhanced with:

* 🔐 Advanced phishing detection
* 🌐 Real-time URL reputation checking
* 🧠 Deep learning models
* 📊 Advanced URL feature extraction
* 📈 Detection history
* 🗄️ Database integration
* 👤 User authentication
* 📋 Scan history
* 📱 Improved mobile UI
* 📊 Analytics dashboard
* ⚡ REST API
* ☁️ Cloud deployment
* 🔔 Security alerts

---

## ☁️ Deployment

The project includes a `vercel.json` configuration file, allowing the project to be prepared for deployment on supported platforms.

For production deployment, configure the required Python runtime and server settings according to the hosting provider.

---

## 🎓 Project Purpose

This project was developed for **educational and academic purposes** to demonstrate how Machine Learning can be integrated with a Flask web application for URL classification.

It combines:

```text
Machine Learning
       +
Python
       +
Flask
       +
Web Development
       +
Cybersecurity
```

---

## 👨‍💻 Author

**Karthik**

B.Sc. Computer Science Student

---

## 📜 License

This project is created for **educational purposes**.

You are free to modify and improve the project for learning and academic use.
