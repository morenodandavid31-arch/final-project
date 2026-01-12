# 🤖 Addiction Data Chatbot

A friendly, minimal chatbot built with Python and Streamlit that queries addiction population data and uses Google Gemini AI for intelligent responses.

## Features

✨ **Smart Data Search** - Queries addiction population dataset
🤖 **AI-Powered** - Google Gemini API integration for enhanced answers
📊 **Statistics** - Real-time data analysis and insights
🎨 **Minimal UI** - Clean, user-friendly Streamlit interface
💾 **Quick Questions** - Pre-built common queries
📱 **Responsive** - Works on desktop and mobile

## Project Structure

```
david_chatbot/
├── app.py                              # Streamlit web UI
├── chatbot.py                          # Core chatbot logic
├── addiction_population_data.csv       # Dataset (3000+ records)
├── requirements.txt                    # Python dependencies
├── .env.example                        # Environment variables template
├── README.md                           # This file
└── .env                                # Your actual API key (create from .env.example)
```

## Installation

### 1. Clone/Setup the Project

```bash
cd c:\Users\Lenovo\Documents\Projects\david_chatbot
```

### 2. Create Virtual Environment (Optional but Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Get Gemini API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Click "Create API Key"
3. Copy your API key

### 5. Configure Environment

Create a `.env` file (copy from `.env.example`):

```bash
# Windows (PowerShell)
copy .env.example .env

# macOS/Linux
cp .env.example .env
```

Edit `.env` and add your API key:

```
GOOGLE_API_KEY=your_actual_api_key_here
```

⚠️ **Never commit `.env` to version control!** It's already in `.gitignore`.

## Running the Chatbot

### Start Streamlit App

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

### Usage Examples

- "What's the average age?"
- "Show me employment statistics"
- "Tell me about smoking patterns"
- "Mental health analysis by country"
- "Compare males and females"

## Data Fields

The dataset contains 3,000+ records with the following fields:

| Field                | Type    | Example                    |
| -------------------- | ------- | -------------------------- |
| name                 | String  | Michael Bates              |
| age                  | Integer | 66                         |
| gender               | String  | Male/Female/Other          |
| country              | String  | Yemen                      |
| city                 | String  | Martinmouth                |
| employment_status    | String  | Employed, Unemployed, etc. |
| smokes_per_day       | Integer | 5                          |
| drinks_per_week      | Integer | 4                          |
| mental_health_status | String  | Good, Average, Poor        |
| bmi                  | Float   | 22.4                       |
| therapy_history      | String  | Current, Past, None        |
| health_issues        | Boolean | True/False                 |

## API Integration

### How It Works

1. **User asks a question** in the Streamlit interface
2. **Chatbot searches the dataset** for relevant records
3. **Statistics are extracted** from matching data
4. **Gemini API generates response** with data context
5. **Response is displayed** with data source attribution

### Error Handling

- If API key is missing, you'll see a warning and get generic responses
- Failed API calls show error messages
- The chatbot continues to function for dataset searches even without API

## Deployment on Streamlit Cloud

### 1. Push to GitHub

```bash
git init
git add .
git commit -m "Initial commit: Addiction chatbot"
git remote add origin your_github_repo_url
git push -u origin main
```

### 2. Deploy on Streamlit Cloud

1. Go to [Streamlit Cloud](https://share.streamlit.io/)
2. Sign in with GitHub
3. Click "New app"
4. Select your repository and `app.py`
5. Click "Deploy"

### 3. Add Secrets

In Streamlit Cloud dashboard:

1. Go to your app settings
2. Add "Secrets" section
3. Add `GOOGLE_API_KEY=your_key`

The app will use environment variables securely.

## Alternative Deployment Options

### Using Heroku

```bash
# Create Procfile
echo "web: streamlit run app.py" > Procfile

# Create setup.sh
echo "mkdir -p ~/.streamlit/
echo \"
[server]
headless = true
port = \$PORT
enableCORS = false
\" > ~/.streamlit/config.toml" > setup.sh

# Deploy
heroku create your_app_name
heroku config:set GOOGLE_API_KEY=your_key
git push heroku main
```

### Using Docker

```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

Build and run:

```bash
docker build -t chatbot .
docker run -p 8501:8501 -e GOOGLE_API_KEY=your_key chatbot
```

## Customization

### Add More Questions

Edit `app.py` and modify the `quick_questions` list:

```python
quick_questions = [
    "Your custom question 1",
    "Your custom question 2",
]
```

### Change Colors/Theme

Edit the CSS in `app.py`:

```python
st.markdown("""
<style>
    /* Your custom CSS */
</style>
""", unsafe_allow_html=True)
```

### Modify Data Processing

Edit `chatbot.py` to add custom search or analysis methods in the `AddictionChatbot` class.

## Troubleshooting

### "No API key found" warning

- Ensure `.env` file exists in project root
- Check that `GOOGLE_API_KEY=your_key` is in the file
- Restart Streamlit: `Ctrl+C` and run `streamlit run app.py` again

### Slow responses

- First query takes longer (API initialization)
- Subsequent queries are faster
- Check internet connection

### Data not found

- Try different keywords
- The search is case-insensitive
- It searches across multiple columns

## Performance Tips

- Dataset loads once on startup
- Responses are cached in session state
- Quick questions have instant triggers
- Statistics are computed efficiently

## Privacy & Security

✅ Data stays local (no uploads to AI)
✅ Only query text + summaries sent to Gemini
✅ API key stored locally in `.env`
✅ Never commit `.env` to Git

## Future Enhancements

- 📈 Export data to CSV/PDF
- 📊 Advanced visualizations and charts
- 🔐 User authentication
- 💾 Chat history export
- 🎯 Custom dataset upload
- 🌐 Multi-language support

## Requirements

- Python 3.8+
- 2GB RAM minimum
- Internet connection (for Gemini API)
- ~50MB disk space

## License

MIT License - Feel free to use and modify!

## Support

For issues or questions:

1. Check the troubleshooting section
2. Review Streamlit docs: https://docs.streamlit.io/
3. Check Google Gemini docs: https://ai.google.dev/

---

Built with ❤️ for addiction data analysis and research.
