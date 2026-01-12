# 🚀 Quick Start Guide

## 5-Minute Setup

### For Windows Users

```bash
# 1. Open PowerShell in the project folder

# 2. Run setup
python setup.py

# 3. When asked, paste your Gemini API key (get it from https://makersuite.google.com/app/apikey)

# 4. Start the app
run.bat
```

### For Mac/Linux Users

```bash
# 1. Open Terminal in the project folder

# 2. Run setup
python3 setup.py

# 3. When asked, paste your Gemini API key

# 4. Make script executable and start
chmod +x run.sh
./run.sh
```

## Get Your API Key (2 minutes)

1. Go to **https://makersuite.google.com/app/apikey**
2. Click **"Create API Key"**
3. Copy the key that appears
4. Paste it when setup.py asks
5. Done! ✅

## What Happens Next

- Browser opens automatically to `http://localhost:8501`
- You'll see the chatbot interface
- Try asking: "What's the average age?"
- The app searches your data and Gemini provides insights

## Common Questions

**Q: Do I need a Google account?**
A: Yes, but it's free. Sign in with any Google account.

**Q: Is the API free?**
A: Google Gemini API is FREE for a generous number of calls per minute.

**Q: My API key isn't working?**
A: Check that:

- You copied the ENTIRE key
- It's pasted in `.env` file
- Restart the app (Ctrl+C, then run again)

**Q: The chatbot says "No API key found"**
A: Check that `.env` file exists in the project folder with your key.

## Next Steps

- 📖 Read [README.md](README.md) for full documentation
- 🎨 Customize the UI by editing `app.py`
- 📊 Add more data fields by modifying `chatbot.py`
- 🚀 Deploy to Streamlit Cloud (free!)

## Deploy to Cloud (5 minutes)

### Streamlit Cloud (Easiest)

```bash
# 1. Push to GitHub
git init
git add .
git commit -m "Add chatbot"
git remote add origin https://github.com/YOUR_USER/chatbot.git
git push -u origin main

# 2. Go to https://share.streamlit.io/
# 3. Connect GitHub, select repo and app.py
# 4. In app settings, add GOOGLE_API_KEY secret
# 5. Done! Share the URL
```

---

**Questions?** See README.md or the troubleshooting section.

Happy chatting! 🤖✨
