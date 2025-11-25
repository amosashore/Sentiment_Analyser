# Sentiment Analyzer App

A simple Flask-based sentiment analysis web application that analyzes text and determines whether it's positive, negative, or neutral.

## Features

- **Real-time Sentiment Analysis**: Analyzes text input and classifies sentiment as Positive, Negative, or Neutral
- **Confidence Score**: Displays confidence percentage for the sentiment prediction
- **Modern UI**: Beautiful gradient background with glass-morphism design
- **Responsive Design**: Works seamlessly across different screen sizes

## Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd Sentiment_App
```

2. Create a virtual environment (optional but recommended):
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the application:
```bash
python app.py
```

2. Open your browser and navigate to:
```
http://127.0.0.1:5000
```

3. Enter text in the input field and click "Analyze Sentiment" to see results

## Technologies Used

- **Backend**: Flask (Python)
- **Frontend**: HTML, CSS
- **Design**: Glass-morphism UI with gradient backgrounds

## How It Works

The app uses a simple keyword-based approach to analyze sentiment:
- Counts positive and negative words in the input text
- Calculates sentiment based on word frequency
- Displays confidence score based on the proportion of sentiment words

## Project Structure

```
Sentiment_App/
├── app.py              # Flask application
├── static/
│   └── style.css       # Styling
├── templates/
│   └── index.html      # HTML template
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## License

MIT License
