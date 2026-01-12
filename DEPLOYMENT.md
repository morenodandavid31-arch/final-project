# 🚀 Deployment Guide

## Option 1: Streamlit Cloud (RECOMMENDED - Free)

### Prerequisites

- GitHub account (free)
- Repository with this code pushed

### Steps

#### 1. Push Code to GitHub

```bash
# Initialize git (if not done)
git init

# Add all files
git add .
git config user.name "Your Name"
git config user.email "your.email@gmail.com"
git commit -m "Initial commit: Addiction Data Chatbot"

# Create repository on GitHub first, then:
git remote add origin https://github.com/YOUR_USERNAME/chatbot.git
git branch -M main
git push -u origin main
```

#### 2. Deploy on Streamlit Cloud

1. Go to **https://share.streamlit.io/**
2. Sign in with GitHub
3. Click **"New app"**
4. Select:
   - Repository: `YOUR_USERNAME/chatbot`
   - Branch: `main`
   - Main file path: `app.py`
5. Click **"Deploy"**

#### 3. Add API Key Secret

1. Once deployed, go to **Settings** (⚙️ icon)
2. Click **"Secrets"**
3. Paste:
   ```
   GOOGLE_API_KEY = "your_actual_api_key_here"
   ```
4. Save
5. App reloads automatically with your API key ✅

#### 4. Share Your App!

- Your URL: `https://share.streamlit.io/YOUR_USERNAME/chatbot/main/app.py`
- Click **"Share"** button to get shareable link
- Send to friends/colleagues

---

## Option 2: Heroku (Paid - $5-7/month)

### Prerequisites

- Heroku account
- GitHub repository
- Credit card for hobby dyno

### Steps

#### 1. Create Heroku App

```bash
# Install Heroku CLI: https://devcenter.heroku.com/articles/heroku-cli

# Login
heroku login

# Create app
heroku create your-app-name
```

#### 2. Add Configuration Files

Create `Procfile`:

```
web: streamlit run app.py --logger.level=error
```

Create `runtime.txt`:

```
python-3.10.12
```

Create `setup.sh`:

```bash
mkdir -p ~/.streamlit/
echo "[server]
headless = true
port = \$PORT
enableCORS = false
[browser]
gatherUsageStats = false" > ~/.streamlit/config.toml
```

#### 3. Add Files & Deploy

```bash
git add Procfile runtime.txt setup.sh
git commit -m "Add Heroku config files"
git push heroku main
```

#### 4. Set Environment Variable

```bash
heroku config:set GOOGLE_API_KEY="your_api_key"
heroku logs --tail  # Watch deployment
```

#### 5. Open Your App

```bash
heroku open
```

Your app is live! URL: `https://your-app-name.herokuapp.com`

---

## Option 3: Docker (Advanced)

### Prerequisites

- Docker installed
- Docker Hub account (free)

### Steps

#### 1. Create Dockerfile

```dockerfile
FROM python:3.10-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy app
COPY . .

# Expose port
EXPOSE 8501

# Health check
HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

# Run app
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

#### 2. Create .dockerignore

```
venv/
__pycache__/
*.pyc
.git/
.env
.streamlit/secrets.toml
```

#### 3. Build & Run Locally

```bash
# Build
docker build -t chatbot .

# Run
docker run -p 8501:8501 -e GOOGLE_API_KEY="your_key" chatbot
```

Open http://localhost:8501

#### 4. Deploy to Docker Hub

```bash
# Login
docker login

# Tag image
docker tag chatbot:latest your-username/chatbot:latest

# Push
docker push your-username/chatbot:latest
```

#### 5. Deploy to Cloud Run (Google Cloud)

```bash
# Push to Google Container Registry
docker tag chatbot:latest gcr.io/your-project/chatbot:latest
docker push gcr.io/your-project/chatbot:latest

# Deploy
gcloud run deploy chatbot \
  --image gcr.io/your-project/chatbot:latest \
  --port 8501 \
  --set-env-vars="GOOGLE_API_KEY=your_key"
```

---

## Option 4: AWS (Advanced)

### Using AWS AppRunner

```bash
# Push to ECR
aws ecr create-repository --repository-name chatbot
docker build -t chatbot .
docker tag chatbot:latest YOUR_ACCOUNT.dkr.ecr.REGION.amazonaws.com/chatbot:latest
aws ecr get-login-password | docker login --username AWS --password-stdin YOUR_ACCOUNT.dkr.ecr.REGION.amazonaws.com
docker push YOUR_ACCOUNT.dkr.ecr.REGION.amazonaws.com/chatbot:latest

# Create AppRunner service in AWS console
# Point to your ECR image
# Set GOOGLE_API_KEY environment variable
# Deploy!
```

---

## Comparison Table

| Platform             | Cost      | Ease       | Speed     | Best For       |
| -------------------- | --------- | ---------- | --------- | -------------- |
| **Streamlit Cloud**  | Free      | ⭐⭐⭐⭐⭐ | Fast      | Quick sharing  |
| **Heroku**           | $5-7/mo   | ⭐⭐⭐⭐   | Fast      | Small projects |
| **Docker + AWS**     | $5-30/mo  | ⭐⭐       | Very fast | Production     |
| **Google Cloud Run** | Free tier | ⭐⭐⭐     | Very fast | Scalable       |

## Performance Tips

### For Streamlit Cloud

- Use `@st.cache_data` for data loading
- Minimize CSS/HTML
- Keep image sizes small

### For Docker

- Use slim Python image (as shown)
- Clear pip cache
- Multi-stage builds for smaller images

### General

- Enable gzip compression
- Cache API responses
- Lazy load components

## Monitoring & Logging

### Streamlit Cloud

- Built-in logs visible in web interface
- Email alerts for errors

### Heroku

```bash
heroku logs --tail
heroku logs --lines 50  # Last 50 lines
```

### Docker/Google Cloud Run

- Cloud Logging built-in
- Structured logs support

## Troubleshooting Deployment

### "Module not found" error

```bash
# Verify all packages in requirements.txt
pip freeze > requirements.txt
git add requirements.txt
git commit -m "Update requirements"
git push
```

### API key not working

- Use **secrets/environment variables**, not hardcoded
- Check platform's secret management UI
- Verify API key is valid

### Slow startup

- App loading takes 2-3 seconds initially
- Streamlit caches data automatically
- First user sees 5-10 second wait

### Port already in use

```bash
# Run on different port locally
streamlit run app.py --server.port 8502
```

## Security Checklist

- ✅ API key in secrets, NOT code
- ✅ Requirements.txt pinned versions
- ✅ .env NOT committed to Git
- ✅ HTTPS enabled (automatic on Streamlit/Heroku)
- ✅ CORS configured
- ✅ No sensitive data in logs

## Updating Live App

### On Streamlit Cloud

Just push to GitHub - auto redeploys!

```bash
git push origin main  # Auto-deployed
```

### On Heroku

```bash
git push heroku main
```

### Docker/AWS

```bash
docker build -t chatbot .
docker push YOUR_REGISTRY/chatbot:latest
# Redeploy in console or via CLI
```

## Domain Setup

### Streamlit Cloud

- Paid upgrade for custom domain
- Or use free subdomain

### Heroku

- Use `heroku domains:add yourdomain.com`
- Update DNS settings at registrar

### AWS/Google Cloud

- Use Cloud CDN
- Route 53 or equivalent
- SSL certificate auto-provisioned

## Cost Estimations

**Streamlit Cloud (Free)**: $0

- Perfect for personal/demo projects

**Heroku (Hobby)**: $5/month

- 1 dyno, 512MB RAM
- Sleeps after 30 min inactivity

**Google Cloud Run**: Free tier + $0.00001667/invocation

- Typically $5-20/month
- Scales automatically

**AWS EC2**: $5-100+/month

- Full control
- Depends on instance size

## Next Steps

1. Choose deployment platform
2. Follow steps above
3. Test app in production
4. Share URL with team
5. Monitor logs & performance
6. Update code as needed

---

**Need help?**

- Streamlit Docs: https://docs.streamlit.io/deploy
- Heroku Docs: https://devcenter.heroku.com/
- Docker Docs: https://docs.docker.com/

Happy deploying! 🚀
