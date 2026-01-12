# 🔐 Security Guide - Protecting Your API Key

## The Problem

Your `.env` file contains:

```
GOOGLE_API_KEY=AIzaSyDGuJMWGYgtR8qpy5RSczd9SXUjJFKp...
```

This MUST NEVER be pushed to GitHub or included in your Streamlit deployment!

## Solution: Use Environment Variables

### ✅ For GitHub (Local Development)

Your setup is **already secure**:

1. **`.env` is in `.gitignore`** ✓

   - Not committed to Git
   - Only stored on your computer

2. **`.env.example` is public** ✓
   - Safe to commit
   - Shows structure without real keys

**Verify your files:**

```bash
# Check what will be committed
git status

# Should show .env is NOT listed
# Should show .env.example IS listed
```

### ✅ For Streamlit Cloud (Production)

**When deploying to Streamlit Cloud:**

1. **Do NOT push `.env` file** ❌
2. **Do use Streamlit Secrets** ✓

#### Step 1: Ensure .env is NOT in GitHub

```bash
# Check if .env was accidentally committed
git log --all -- .env

# If it appears, remove it:
git rm --cached .env
git commit -m "Remove sensitive .env file"
git push
```

#### Step 2: Add Secrets in Streamlit Cloud

**When you deploy to Streamlit Cloud:**

1. Go to your app at `https://share.streamlit.io/YOUR_USERNAME/david_chatbot/main/app.py`
2. Click **Settings** ⚙️ (top right)
3. Click **Secrets**
4. Paste this (with your REAL API key):

```toml
GOOGLE_API_KEY = "AIzaSyDGuJMWGYgtR8qpy5RSczd9SXUjJFKp..."
```

5. Click **Save**

**App auto-reloads with your secret** ✓

---

## Current Setup Status

### ✅ What's Already Secure

| Item                   | Status            | Location             |
| ---------------------- | ----------------- | -------------------- |
| `.env` (your real key) | ✅ Hidden         | Local computer only  |
| `.gitignore`           | ✅ Configured     | Won't commit secrets |
| `.env.example`         | ✅ Public         | Safe to share        |
| API key in code        | ✅ Using env vars | Not hardcoded        |

### ✅ How Your Code Reads the Key

```python
# In chatbot.py
self.api_key = api_key or os.getenv("GOOGLE_API_KEY")
```

This safely reads from:

- `.env` file locally
- Streamlit Secrets in cloud
- Environment variables

---

## Upload to GitHub Safely

### 1. Verify Nothing Sensitive is Committed

```bash
cd c:\Users\Lenovo\Documents\Projects\david_chatbot

# Check git status
git status

# Important: .env should NOT be listed
```

### 2. Push to GitHub

```bash
# Add all files except .env (which is in .gitignore)
git add .

# Commit
git commit -m "Add addiction chatbot - ready for production"

# Push to GitHub
git push origin main
```

### 3. Verify on GitHub

Go to your GitHub repo and verify:

- ✅ `app.py` is there
- ✅ `chatbot.py` is there
- ✅ `requirements.txt` is there
- ✅ `.env.example` is there (shows template)
- ❌ `.env` is NOT there (not visible)

---

## Deploy to Streamlit Cloud

### Step 1: GitHub Connection

1. Go to https://share.streamlit.io/
2. Click "New app"
3. Select your GitHub repo
4. Select branch: `main`
5. Select file: `app.py`
6. Click "Deploy"

### Step 2: Add Secret

After app deploys (2-3 minutes):

1. Click **Settings** ⚙️
2. Click **Secrets**
3. Add:

```toml
GOOGLE_API_KEY = "YOUR_ACTUAL_KEY_HERE"
```

4. Click **Save**

**Your app now has access to the API key!** ✓

---

## Common Issues & Solutions

### Problem: "No API key found" on Streamlit

**Solution:**

- Go to app Settings → Secrets
- Verify `GOOGLE_API_KEY` is added
- Check spelling exactly matches code
- Wait 30 seconds, refresh browser

### Problem: "API key accidentally in GitHub"

**Solution (remove it):**

```bash
# Remove from history
git filter-branch --tree-filter 'rm -f .env' HEAD

# Force push (WARNING: changes history)
git push origin main --force

# Regenerate your API key immediately!
# Old key is now public
```

Then go to Google AI Studio and create a new key.

### Problem: Other files with secrets

Check for:

```bash
# Don't commit passwords or keys in these files
grep -r "api_key\|password\|secret" --include="*.py" --include="*.md"
```

---

## Files That Can Be Safely Shared

### ✅ Safe to Push to GitHub

```
app.py                          (code is public)
chatbot.py                      (code is public)
addiction_population_data.csv   (data is public)
requirements.txt                (dependencies are public)
README.md                       (documentation)
.env.example                    (template, no real keys)
.gitignore                      (configuration)
.streamlit/config.toml          (public settings)
```

### ❌ NEVER Push to GitHub

```
.env                            (REAL API KEY!)
.streamlit/secrets.toml         (Streamlit secrets)
venv/                           (local dependencies)
__pycache__/                    (compiled Python)
*.log                           (logs may contain secrets)
```

---

## Best Practices Checklist

- [ ] `.env` is in `.gitignore`
- [ ] `.env` file exists locally with real key
- [ ] `.env.example` exists in GitHub (template)
- [ ] Never hardcode API keys in code
- [ ] Use `os.getenv("GOOGLE_API_KEY")` to read keys
- [ ] Add API key to Streamlit Secrets (not code)
- [ ] Verify `.env` NOT in GitHub before pushing
- [ ] Regenerate key if accidentally exposed
- [ ] Use strong, unique API keys
- [ ] Never share `.env` file with anyone

---

## Environment Variable Order

Your code checks in this order:

```python
api_key = api_key or os.getenv("GOOGLE_API_KEY")
```

1. **Parameter passed to function** (if provided)
2. **`GOOGLE_API_KEY` environment variable** (from `.env` or Streamlit Secrets)
3. **Default to None** (no API key)

---

## How Streamlit Cloud Accesses Secrets

When you deploy on Streamlit Cloud:

```
GitHub Repo
    ├─ app.py (reads GOOGLE_API_KEY from environment)
    ├─ chatbot.py
    └─ NO .env file
        ↓
Streamlit Cloud Server
    ├─ Runs app.py
    ├─ Loads Secrets you added
    ├─ Sets GOOGLE_API_KEY environment variable
    └─ app.py can read it with os.getenv("GOOGLE_API_KEY")
```

---

## Quick Commands

```bash
# Check git will ignore .env
git check-ignore -v .env

# See what will be committed
git diff --cached --name-only

# Remove .env if accidentally staged
git reset .env

# Verify .env is in .gitignore
cat .gitignore | grep .env
```

---

## For Added Security (Optional)

### Rotate Your API Key Regularly

- Go to https://makersuite.google.com/app/apikey
- Delete old key
- Create new key
- Update Streamlit Secrets

### Use Key Restrictions (In Google Console)

- Restrict API key to only Gemini API
- Restrict to your app domains
- Set quota limits

### Monitor Usage

- Check Google Cloud Console for API usage
- Set up billing alerts
- Review unusual activity

---

## Summary

**Your current setup is SECURE! ✅**

| Step                      | Status |
| ------------------------- | ------ |
| .env hidden from Git      | ✅     |
| .gitignore configured     | ✅     |
| Code uses env variables   | ✅     |
| Ready to push to GitHub   | ✅     |
| Ready for Streamlit Cloud | ✅     |

**Next steps:**

1. Push to GitHub (API key stays hidden)
2. Deploy to Streamlit Cloud
3. Add API key to Streamlit Secrets
4. Done! 🎉

Your app is production-ready and secure!
