# 🏥 Meddy - AI-Powered Medical Chatbot

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-2.3.3-000000?style=for-the-badge&logo=flask&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-2.0.1-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

**An intelligent medical chatbot that analyzes symptoms and provides preliminary disease predictions using Natural Language Processing and Machine Learning**

[![GitHub](https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github)](https://github.com/Anishithavaram-4242/medical-chatbot)
[![Issues](https://img.shields.io/github/issues/Anishithavaram-4242/medical-chatbot?style=for-the-badge)](https://github.com/Anishithavaram-4242/medical-chatbot/issues)
[![Stars](https://img.shields.io/github/stars/Anishithavaram-4242/medical-chatbot?style=for-the-badge)](https://github.com/Anishithavaram-4242/medical-chatbot/stargazers)

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Technology Stack](#-technology-stack) • [Demo](#-demo)

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Technology Stack](#-technology-stack)
- [Installation](#-installation)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [How It Works](#-how-it-works)
- [Architecture](#-architecture)
- [Future Enhancements](#-future-enhancements)
- [Disclaimer](#-disclaimer)
- [Contributing](#-contributing)
- [License](#-license)
- [Author](#-author)

---

## 🎯 Overview

**Meddy** is an end-to-end medical chatbot application that leverages advanced Natural Language Processing (NLP) and Machine Learning techniques to analyze user symptoms and provide preliminary disease predictions. The system uses a neural network for symptom recognition and a classification model for disease prediction, making it a comprehensive healthcare assistance tool.

### ✨ Key Highlights

| Feature | Description |
|---------|-------------|
| 🤖 **AI-Powered** | Utilizes PyTorch neural networks for intelligent symptom recognition |
| 💬 **Interactive Chat** | Modern, user-friendly web interface with real-time suggestions |
| 🎯 **Accurate Predictions** | Machine learning model trained on comprehensive medical datasets |
| 🔍 **Symptom Analysis** | Analyzes multiple symptoms to provide accurate disease predictions |
| ⚠️ **Severity Assessment** | Evaluates symptom severity and provides appropriate recommendations |
| 📱 **Responsive Design** | Works seamlessly on desktop and mobile devices |

---

## ✨ Features

### 🎯 Core Functionality

#### 1. **Symptom Recognition**
   - ✅ Natural language understanding of user-described symptoms
   - ✅ Real-time autocomplete suggestions for symptoms
   - ✅ Confidence scoring for symptom identification
   - ✅ Support for multiple symptom descriptions

#### 2. **Disease Prediction**
   - ✅ Multi-symptom analysis for accurate predictions
   - ✅ Disease description and detailed information
   - ✅ Precautionary measures and recommendations
   - ✅ Probability-based predictions

#### 3. **Severity Assessment**
   - ✅ Automatic severity calculation based on symptom weights
   - ✅ Alerts for severe symptoms requiring immediate medical attention
   - ✅ Personalized recommendations based on symptom severity

#### 4. **User Experience**
   - ✅ Modern, intuitive chat interface with gradient design
   - ✅ Real-time symptom suggestions with autocomplete
   - ✅ Smooth animations and transitions
   - ✅ Mobile-responsive design
   - ✅ Loading indicators for better UX

---

## 🛠 Technology Stack

### Backend Technologies

| Technology | Version | Purpose |
|------------|---------|---------|
| **Python** | 3.8+ | Core programming language |
| **Flask** | 2.3.3 | Web framework for API and routing |
| **PyTorch** | 2.0.1 | Deep learning framework for neural network |
| **NLTK** | 3.8.1 | Natural Language Processing toolkit |
| **scikit-learn** | 1.3.0 | Machine learning library for disease classification |
| **Pandas** | 2.0.3 | Data manipulation and analysis |
| **NumPy** | 1.24.3 | Numerical computing |

### Frontend Technologies

| Technology | Purpose |
|------------|---------|
| **HTML5/CSS3** | Modern web standards |
| **JavaScript (jQuery)** | Interactive functionality |
| **Bootstrap 5** | Responsive UI framework |
| **Font Awesome 6** | Icon library |

### Machine Learning Components

- **Neural Network**: Multi-layer perceptron for symptom classification
- **Bag of Words**: Text vectorization technique
- **Stemming**: Word normalization using Porter Stemmer
- **Classification Model**: Trained model for disease prediction

---

## 📦 Installation

### Prerequisites

- ✅ Python 3.8 or higher
- ✅ pip (Python package manager)
- ✅ Git (optional, for cloning)

### Step-by-Step Installation

#### Step 1: Clone the Repository

```bash
git clone https://github.com/Anishithavaram-4242/medical-chatbot.git
cd medical-chatbot
```

#### Step 2: Create Virtual Environment (Recommended)

**Windows:**
```bash
py -3 -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

#### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

#### Step 4: Download NLTK Data

Open Python shell and run:

```python
import nltk
nltk.download('punkt')
```

Or use command line:
```bash
python -c "import nltk; nltk.download('punkt')"
```

#### Step 5: Verify File Structure

Ensure the following files and directories exist:

```
medical-chatbot/
├── app.py                      # Main Flask application
├── nnet.py                     # Neural network model definition
├── nltk_utils.py               # NLP utility functions
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
│
├── models/                     # Trained models
│   ├── data.pth               # PyTorch neural network model
│   └── fitted_model.pickle2   # Disease prediction model
│
├── data/                       # Datasets
│   ├── dataset.csv            # Training dataset
│   ├── symptom_Description.csv
│   ├── symptom_precaution.csv
│   ├── Symptom-severity.csv
│   └── list_of_symptoms.pickle
│
├── static/                     # Static files
│   ├── css/
│   ├── js/
│   └── assets/
└── templates/                  # HTML templates
    └── index.html             # Main chat interface
```

---

## 🚀 Usage

### Running the Application

1. **Activate your virtual environment** (if using one)

2. **Start the Flask server:**
   ```bash
   python app.py
   ```
   Or:
   ```bash
   flask run
   ```

3. **Open your browser** and navigate to:
   ```
   http://127.0.0.1:5000
   ```

### 📖 How to Use the Chatbot

1. **Describe Symptoms**: Type your symptoms one at a time in natural language
   - 💡 Example: "I have a headache"
   - 💡 Example: "My stomach hurts"
   - 💡 Example: "I feel nauseous"

2. **Get Suggestions**: Use the autocomplete feature to select from suggested symptoms

3. **Add Multiple Symptoms**: Continue adding symptoms for better accuracy

4. **Get Prediction**: Type **"Done"** when you've entered all symptoms

5. **Review Results**: The chatbot will provide:
   - 🎯 Predicted disease
   - 📝 Disease description
   - 💊 Precautionary measures
   - ⚠️ Severity assessment (if applicable)

6. **Start Over**: Click the refresh icon to start a new session

---

## 📁 Project Structure

```
medical-chatbot/
│
├── 📄 app.py                      # Main Flask application
├── 📄 nnet.py                     # Neural network model definition
├── 📄 nltk_utils.py               # NLP utility functions
├── 📄 requirements.txt             # Python dependencies
├── 📄 README.md                   # Project documentation
├── 📄 QUICKSTART.md               # Quick start guide
│
├── 📁 models/                     # Trained models
│   ├── 📄 data.pth               # PyTorch neural network model
│   └── 📄 fitted_model.pickle2   # Disease prediction model
│
├── 📁 data/                       # Datasets
│   ├── 📄 dataset.csv            # Training dataset
│   ├── 📄 symptom_Description.csv
│   ├── 📄 symptom_precaution.csv
│   ├── 📄 Symptom-severity.csv
│   └── 📄 list_of_symptoms.pickle
│
├── 📁 static/                     # Static files
│   ├── 📁 css/
│   │   └── 📄 style.css         # Stylesheet
│   ├── 📁 js/
│   │   └── 📄 main.js           # Frontend JavaScript
│   └── 📁 assets/
│       └── 📁 files/
│           └── 📄 ds_symptoms.txt
│
└── 📁 templates/                  # HTML templates
    └── 📄 index.html             # Main chat interface
```

---

## 🔬 How It Works

### 1. Symptom Recognition Pipeline

```
User Input 
    ↓
Tokenization (NLTK)
    ↓
Stemming (Porter Stemmer)
    ↓
Bag of Words Vectorization
    ↓
Neural Network (PyTorch)
    ↓
Symptom Tag + Confidence Score
```

**Process Details:**
- **Tokenization**: Breaks down user input into individual words
- **Stemming**: Reduces words to their root forms for better matching
- **Bag of Words**: Converts text to numerical vectors
- **Neural Network**: Classifies the input and returns symptom tag with confidence score

### 2. Disease Prediction Pipeline

```
Symptoms Set
    ↓
Feature Vector Creation (Binary)
    ↓
Classification Model (scikit-learn)
    ↓
Disease Prediction
    ↓
Retrieve Disease Information
    ↓
Description + Precautions + Severity Assessment
```

**Process Details:**
- **Feature Vector**: Creates binary vector representing presence/absence of symptoms
- **Classification Model**: Predicts disease based on symptom combination
- **Post-processing**: Retrieves disease information, precautions, and severity assessment

---

## 🏗 Architecture

### System Architecture

```
┌─────────────────┐
│   Frontend       │
│  (HTML/CSS/JS)   │
└────────┬─────────┘
         │ HTTP Requests
         ↓
┌─────────────────┐
│   Flask API     │
│   (Backend)     │
└────────┬─────────┘
         │
    ┌────┴────┐
    │         │
    ↓         ↓
┌────────┐ ┌──────────────┐
│  NLP   │ │  Disease     │
│ Model  │ │  Prediction │
│(PyTorch)│ │  Model      │
└────────┘ └──────────────┘
```

### Component Interaction

- **Frontend**: Reacts to user input, displays suggestions, and manages chat interface
- **Backend API**: Processes requests, runs ML models, and returns predictions
- **ML Models**: 
  - Neural Network (PyTorch) for symptom recognition
  - Classification Model (scikit-learn) for disease prediction

---

## 📸 Demo

### Features Demonstrated

- ✅ **Symptom Autocomplete**: Real-time suggestions as you type
- ✅ **Multi-Symptom Analysis**: Add multiple symptoms for better accuracy
- ✅ **Disease Prediction**: Get predictions with descriptions and precautions
- ✅ **Severity Warnings**: Alerts for severe symptoms

### Interface Preview

- Modern gradient design with smooth animations
- Real-time symptom suggestions
- Clear message bubbles for user and bot
- Responsive layout for all devices

---

## 🔮 Future Enhancements

- [ ] 🔄 Integration with medical APIs for real-time data
- [ ] 🌍 Multi-language support
- [ ] 🎤 Voice input/output capabilities
- [ ] 📊 User history and session management
- [ ] 🏥 Integration with telemedicine platforms
- [ ] 📈 Enhanced model with more training data
- [ ] 💊 Drug interaction checker
- [ ] 📅 Appointment scheduling feature
- [ ] 👨‍⚕️ Doctor recommendation system
- [ ] 📱 Mobile app development
- [ ] 🔐 User authentication and profiles
- [ ] 📧 Email notifications for follow-ups

---

## ⚠️ Disclaimer

<div align="center">

### ⚠️ IMPORTANT MEDICAL DISCLAIMER ⚠️

</div>

This application is for **educational and informational purposes only**. It is **NOT** a substitute for professional medical advice, diagnosis, or treatment.

**Please Note:**
- ⚕️ Always seek the advice of qualified health providers with any questions you may have regarding a medical condition
- 🚫 Never disregard professional medical advice or delay seeking it because of information from this application
- 🆘 In case of medical emergencies, contact your local emergency services immediately
- 📋 The predictions provided by this chatbot are preliminary and should not be used as the sole basis for medical decisions

**The developers and contributors are not responsible for any consequences arising from the use of this application.**

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

### Contribution Steps

1. 🍴 Fork the repository
2. 🌿 Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. 💾 Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. 📤 Push to the branch (`git push origin feature/AmazingFeature`)
5. 🔄 Open a Pull Request

### Contribution Guidelines

- Follow the existing code style
- Add comments for complex logic
- Update documentation as needed
- Test your changes thoroughly

---

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

---

## 👩‍💻 Author

<div align="center">

### **Anishitha Varma**

[![GitHub](https://img.shields.io/badge/GitHub-@Anishithavaram--4242-181717?style=for-the-badge&logo=github)](https://github.com/Anishithavaram-4242)
[![Repository](https://img.shields.io/badge/Repository-medical--chatbot-181717?style=for-the-badge&logo=github)](https://github.com/Anishithavaram-4242/medical-chatbot)

</div>

### Project Highlights

This project demonstrates expertise in:

- 🧠 **Natural Language Processing** techniques
- 🤖 **Deep Learning** with PyTorch
- 🌐 **Web Application Development** with Flask
- 📊 **Machine Learning** model deployment
- 🎨 **Frontend Development** and UI/UX design
- 🔧 **Full-Stack Development** capabilities

---

## 🙏 Acknowledgments

- 📚 Medical datasets used for training
- 🛠️ Open-source libraries and frameworks
- 👥 Community contributors and feedback
- 📖 Documentation and tutorials that inspired this project

---

<div align="center">

### ⭐ Star this repo if you find it helpful! ⭐

**Made with ❤️ using Python, Flask, and PyTorch**

[![GitHub stars](https://img.shields.io/github/stars/Anishithavaram-4242/medical-chatbot?style=social)](https://github.com/Anishithavaram-4242/medical-chatbot/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/Anishithavaram-4242/medical-chatbot?style=social)](https://github.com/Anishithavaram-4242/medical-chatbot/network/members)

---

**🚀 Happy Coding! 🚀**

</div>
