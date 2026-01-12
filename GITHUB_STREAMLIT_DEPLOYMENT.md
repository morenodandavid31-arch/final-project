# 🚀 GitHub & Streamlit Deployment - Secure Checklist

## Before Pushing to GitHub

### 1. Verify Sensitive Files Are Hidden

```bash
# Check if .env is in .gitignore
cat .gitignore | grep ".env"
# Should output: .env

# Verify .env won't be committed
git check-ignore -v .env
# Should show: .env

# See what files WILL be committed
git status
# .env should NOT appear in the list
```

### 2. Check Your Files

```bash
# These SHOULD be in git status:
✅ app.py
✅ chatbot.py
✅ addiction_population_data.csv
✅ requirements.txt
✅ .env.example (template only!)
✅ README.md
✅ SECURITY.md

# This should NOT appear:
❌ .env (with your real API key)
```

---

## Step-by-Step: Upload to GitHub

### Option A: Using Git Command Line

```bash
# 1. Navigate to your project
cd c:\Users\Lenovo\Documents\Projects\david_chatbot

# 2. Check status (verify .env is not listed)
git status

# 3. Stage all files (except .env - already in .gitignore)
git add .

# 4. Commit
git commit -m "Add addiction data chatbot - secure and ready for deployment"

# 5. Push to GitHub
git push origin main
```

### Option B: Using GitHub Desktop

1. Open GitHub Desktop
2. Select your repository
3. You should see:
   - ✅ All files except `.env`
4. Write commit message
5. Click "Commit to main"
6. Click "Push origin"

---

## Verify on GitHub

Go to your GitHub repo and verify:

1. ✅ `app.py` exists
2. ✅ `chatbot.py` exists
3. ✅ `requirements.txt` exists
4. ✅ `.env.example` exists
5. ❌ `.env` does NOT exist
6. ✅ `README.md` exists

**If `.env` appears on GitHub - YOU HAVE A PROBLEM!**
See section: "Whoops! API Key Was Pushed"

---

## Deploy to Streamlit Cloud

### Step 1: Go to Streamlit Cloud

1. Open https://share.streamlit.io/
2. Sign in with GitHub account
3. Click "New app"

### Step 2: Select Your Repo

- **Repository**: YOUR_USERNAME/david_chatbot
- **Branch**: main
- **Main file path**: app.py

Click "Deploy"

**Wait 2-5 minutes for deployment...**

### Step 3: Add Your API Key (CRITICAL!)

Once deployed:

1. Click **Settings** ⚙️ (top right corner)
2. Click **Secrets**
3. Paste this (with YOUR actual API key):

```toml
GOOGLE_API_KEY = "AIzaSyDGuJMWGYgtR8qpy5RSczd9SXUjJFKp..."
```

4. Click **Save**

**Your app reloads automatically!** ✓

### Step 4: Test Your App

1. Ask: "What's the average age?"
2. Should get response with data
3. Should see "Source: Dataset + AI Insights"

**If you see error about API key:**

- Go back to Settings → Secrets
- Verify GOOGLE_API_KEY is there
- Check spelling exactly
- Refresh page

---

## Security Checklist

### Before Pushing

- [ ] `.env` file exists on your computer
- [ ] `.env` is in `.gitignore`
- [ ] `.env.example` is in repo (template)
- [ ] Never hardcoded API key in code
- [ ] `os.getenv("GOOGLE_API_KEY")` used in code
- [ ] Git status shows no `.env` file

### After Pushing to GitHub

- [ ] Go to your GitHub repo
- [ ] Verify `.env` file NOT visible
- [ ] Verify `.env.example` IS visible
- [ ] All code files are there
- [ ] README is there

### Before Streamlit Deployment

- [ ] Repository is public (can be private too)
- [ ] Streamlit Cloud connected to GitHub
- [ ] Deploy from `main` branch
- [ ] Select `app.py` as main file

### After Streamlit Deployment

- [ ] App deployed successfully
- [ ] Added API key to Secrets
- [ ] Tested with a question
- [ ] Got a response back
- [ ] No "API key not found" error

---

## Common Issues & Fixes

### Issue: "No API key found" on Streamlit

**Solution:**

```
1. Go to app → Settings ⚙️
2. Click "Secrets"
3. Check GOOGLE_API_KEY is added
4. Verify spelling: GOOGLE_API_KEY (exact case)
5. Wait 30 seconds
6. Refresh browser
7. Try again
```

### Issue: App Shows Error About API Key

**Solution:**

```
1. Check Streamlit Secrets (as above)
2. Verify key is complete (doesn't end with ...)
3. Verify it's in ticks: GOOGLE_API_KEY = "key"
4. Check for extra spaces at end
5. Regenerate new key if needed
```

### Issue: .env File is on GitHub!

**⚠️ YOUR API KEY IS NOW PUBLIC!**

**Immediate steps:**

```
1. Go to https://makersuite.google.com/app/apikey
2. Delete the exposed key immediately
3. Create a new API key
4. Generate a new `.env` file with new key
5. Run these git commands:

git rm --cached .env
git commit -m "Remove .env file from history"
git push origin main

6. Update Streamlit Secrets with new key
```

### Issue: venv/ Folder is on GitHub

**Solution:**

```
1. Add to .gitignore:
   venv/
   __pycache__/
   *.pyc

2. Remove from git:
   git rm --cached -r venv/
   git commit -m "Remove venv from tracking"
   git push origin main
```

---

## File Checklist for GitHub

### ✅ SHOULD Be in GitHub

```
📁 david_chatbot/
├─ 📄 app.py                              (your Streamlit app)
├─ 📄 chatbot.py                          (your AI logic)
├─ 📄 addiction_population_data.csv       (your dataset)
├─ 📄 requirements.txt                    (dependencies)
├─ 📄 .env.example                        (TEMPLATE - no real key!)
├─ 📄 README.md                           (documentation)
├─ 📄 SECURITY.md                         (this guide)
├─ 📄 .gitignore                          (git configuration)
├─ 📄 setup.py                            (setup automation)
├─ 📄 run.bat                             (Windows launcher)
├─ 📄 run.sh                              (Mac/Linux launcher)
├─ 📁 .streamlit/                         (public settings)
│  └─ 📄 config.toml
└─ 📁 .git/                               (git files)
```

### ❌ Should NOT Be in GitHub

```
❌ .env                       (YOUR REAL API KEY!)
❌ venv/                      (local environment)
❌ __pycache__/               (Python cache)
❌ *.pyc                      (compiled Python)
❌ .streamlit/secrets.toml    (Streamlit secrets)
```

---

## Environment Variable Reference

### Local Development (uses .env)

```python
# Your .env file
GOOGLE_API_KEY=AIzaSyDGuJMWGYgtR8qpy5RSczd9SXUjJFKp...

# Your code reads it
api_key = os.getenv("GOOGLE_API_KEY")
# → Gets: AIzaSyDGuJMWGYgtR8qpy5RSczd9SXUjJFKp...
```

### Streamlit Cloud (uses Secrets)

```toml
# Streamlit Cloud Secrets (set in UI)
GOOGLE_API_KEY = "AIzaSyDGuJMWGYgtR8qpy5RSczd9SXUjJFKp..."

# Your code reads it (same code!)
api_key = os.getenv("GOOGLE_API_KEY")
# → Gets: AIzaSyDGuJMWGYgtR8qpy5RSczd9SXUjJFKp...
```

**Your code doesn't change - it just works everywhere!** ✓

---

## URLs You'll Need

| Purpose             | URL                                                                                     |
| ------------------- | --------------------------------------------------------------------------------------- |
| **GitHub**          | https://github.com/YOUR_USERNAME                                                        |
| **Get API Key**     | https://makersuite.google.com/app/apikey                                                |
| **Streamlit Cloud** | https://share.streamlit.io/                                                             |
| **Your App**        | https://share.streamlit.io/YOUR_USERNAME/david_chatbot/main/app.py                      |
| **App Settings**    | https://share.streamlit.io/YOUR_USERNAME/david_chatbot/main/app.py → Settings           |
| **App Secrets**     | https://share.streamlit.io/YOUR_USERNAME/david_chatbot/main/app.py → Settings → Secrets |

---

## Quick Reference

```bash
# Check git will ignore .env
git check-ignore -v .env

# See what will be committed
git status

# Stage changes
git add .

# Commit
git commit -m "message"

# Push to GitHub
git push origin main
```

---

## Done! ✅

Your app is now:

- ✅ Secure (API key hidden)
- ✅ On GitHub (code backed up)
- ✅ On Streamlit Cloud (live and accessible)
- ✅ Ready to share (public URL)

**Share your app URL:** `https://share.streamlit.io/YOUR_USERNAME/david_chatbot/main/app.py`

---

## Next Steps

1. **Test the live app** - Ask it a question
2. **Share with friends** - Send them the URL
3. **Monitor usage** - Check Google Cloud Console
4. **Keep key safe** - Never share `.env` file
5. **Update often** - Push improvements to GitHub

**Congratulations! Your chatbot is now production-ready and secure!** 🎉
