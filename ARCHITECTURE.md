# 🏗️ Project Architecture

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    WEB BROWSER                                   │
│                  (http://localhost:8501)                         │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         │ WebSocket
                         │
┌────────────────────────▼────────────────────────────────────────┐
│                    STREAMLIT APP (app.py)                        │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │ • Chat Interface (Message Display)                       │  │
│  │ • Input Box & Send Button                               │  │
│  │ • Quick Question Buttons                                │  │
│  │ • Statistics Sidebar                                    │  │
│  │ • Data Display (Expandable)                             │  │
│  │ • Session State Management                              │  │
│  └──────────────────────────────────────────────────────────┘  │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         │ Python
                         │
┌────────────────────────▼────────────────────────────────────────┐
│            CHATBOT LOGIC (chatbot.py)                            │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │ AddictionChatbot Class                                   │  │
│  │ • Data Loading (CSV → DataFrame)                        │  │
│  │ • Search Function (Multi-column search)                 │  │
│  │ • Statistics Generator                                  │  │
│  │ • Gemini API Integration                                │  │
│  │ • Response Generation                                   │  │
│  └──────────────────────────────────────────────────────────┘  │
└───────┬────────────────────────────────────────────────┬────────┘
        │                                                │
        │ Read                                           │ API Call
        │                                                │
        │                                    ┌───────────▼──────┐
        │                                    │  Google Gemini   │
        │                                    │   API Cloud      │
        │                                    │  (Generative AI) │
        │                                    └──────────────────┘
        │
┌───────▼──────────────────────────────────────────────────────────┐
│          CSV DATA FILE (addiction_population_data.csv)            │
│  • 3000+ Records                                                  │
│  • 25 Health/Lifestyle Fields                                     │
│  • Indexed in Memory (Pandas DataFrame)                           │
└──────────────────────────────────────────────────────────────────┘
```

## Data Flow Diagram

```
User Question
      │
      ▼
┌─────────────────────────────────┐
│  Streamlit Input Handler        │
│  (Captures text input)          │
└─────────────┬───────────────────┘
              │
              ▼
┌─────────────────────────────────┐
│  Chatbot.process_question()     │
└─────────────┬───────────────────┘
              │
         ┌────┴────┐
         │          │
         ▼          ▼
    Search    Statistics
    Data      Generator
    Filter    (age, BMI,
    Match     drinks, etc)
         │          │
         └────┬─────┘
              │
              ▼
   ┌──────────────────────┐
   │ Prepare Context      │
   │ • Found X records    │
   │ • Stats from results │
   │ • Source attribution │
   └──────────┬───────────┘
              │
              ▼
   ┌──────────────────────┐
   │ Gemini API Call      │
   │ (With context)       │
   └──────────┬───────────┘
              │
              ▼
   ┌──────────────────────┐
   │ Response Generated   │
   │ (AI enriched)        │
   └──────────┬───────────┘
              │
              ▼
┌─────────────────────────────────┐
│  Display to User                │
│ • Response text                 │
│ • Data sample (if found)        │
│ • Source attribution            │
└─────────────────────────────────┘
```

## Component Interaction

```
┌──────────────────────────────────────────────────────────────┐
│                     STREAMLIT FRONTEND                        │
│                                                               │
│  ┌────────────────────┐      ┌──────────────────────────┐  │
│  │  Message History   │      │  Sidebar Controls        │  │
│  │  • User messages   │      │  • Stats display         │  │
│  │  • Bot responses   │      │  • Quick buttons         │  │
│  │  • Data samples    │      │  • Clear chat button     │  │
│  │  • Source info     │      │  • API key warning       │  │
│  └────────────────────┘      └──────────────────────────┘  │
│                                                               │
│  ┌────────────────────────────────────────────────────────┐ │
│  │  Input Area                                            │ │
│  │  • Text input box                                      │ │
│  │  • Send button                                         │ │
│  └────────────────────────────────────────────────────────┘ │
└────────────────┬─────────────────────────────────┬───────────┘
                 │                                 │
         Session State                  st.button triggers
         Management
                 │
                 ▼
        ┌─────────────────────┐
        │  AddictionChatbot   │
        │  (Backend)          │
        │                     │
        │  • df (DataFrame)   │
        │  • model (Gemini)   │
        │  • api_key (str)    │
        └────┬────────┬───────┘
             │        │
             │        └─────────────────┐
             │                          │
             ▼                          ▼
        CSV File              Google Gemini API
        (Pandas)             (Google Cloud)
```

## Request/Response Cycle

```
1. USER INPUT
   ├─ Types question
   ├─ Clicks send/question button
   └─ Text sent to chatbot

2. DATA SEARCH (Chatbot.search_data)
   ├─ Tokenize query
   ├─ Search across multiple columns
   ├─ Filter with regex/string match
   └─ Return matching DataFrame

3. STATISTICS (Chatbot.get_statistics)
   ├─ Calculate mean/median on results
   ├─ Count distributions
   ├─ Generate summary stats
   └─ Prepare context string

4. API CALL (Chatbot.generate_response)
   ├─ Build prompt with context
   ├─ Send to Gemini API
   ├─ Wait for response
   └─ Return generated text

5. DISPLAY (Streamlit)
   ├─ Add message to history
   ├─ Show response
   ├─ Display data if found
   ├─ Show source attribution
   └─ Rerun UI

6. USER SEES RESULT
   └─ Response in chat + data sample
```

## File Dependencies

```
app.py (Main)
  ├─ imports: streamlit, pandas, dotenv
  ├─ imports: chatbot.AddictionChatbot
  ├─ imports: os
  └─ uses: addiction_population_data.csv
           .env (for GOOGLE_API_KEY)

chatbot.py
  ├─ imports: pandas, google-generativeai, os, dotenv
  ├─ class: AddictionChatbot
  │  ├─ method: __init__(csv_path, api_key)
  │  ├─ method: search_data(query)
  │  ├─ method: get_statistics(filters)
  │  ├─ method: generate_response(query, context)
  │  └─ method: process_question(question)
  └─ uses: google.generativeai.GenerativeModel

.env
  └─ contains: GOOGLE_API_KEY=xxxxx

requirements.txt
  ├─ streamlit==1.28.1
  ├─ pandas==2.0.3
  ├─ numpy==1.24.3
  ├─ google-generativeai==0.3.0
  └─ python-dotenv==1.0.0

.streamlit/config.toml
  └─ Streamlit configuration (theme, server settings)

addiction_population_data.csv
  └─ 3000+ records with 25 health fields
```

## Deployment Architectures

### Option 1: Streamlit Cloud

```
GitHub Repository
      │
      ▼
┌──────────────────┐
│ Streamlit Cloud  │
│ • App server     │
│ • Shared storage │
│ • Free tier      │
└──────────────────┘
      │
      ▼
┌──────────────────┐
│ Google Gemini    │
│ API (Cloud)      │
└──────────────────┘
```

### Option 2: Heroku

```
GitHub Repository
      │
      ▼
┌──────────────────┐
│ Heroku Dyno      │
│ • Linux Container│
│ • 512MB RAM      │
│ • Python 3.10    │
└──────────────────┘
      │
      ▼
┌──────────────────┐
│ Google Gemini    │
│ API (Cloud)      │
└──────────────────┘
```

### Option 3: Docker on AWS

```
Docker Image
      │
      ▼
┌──────────────────┐
│ ECR Registry     │
└──────────────────┘
      │
      ▼
┌──────────────────┐
│ Cloud Run/ECS    │
│ • Auto-scaling   │
│ • Load balancing │
└──────────────────┘
      │
      ▼
┌──────────────────┐
│ Google Gemini    │
│ API (Cloud)      │
└──────────────────┘
```

## Data Schema

```
DataFrame Columns (25 total):
├─ ID: int (Unique identifier)
├─ Personal Data:
│  ├─ name: str
│  ├─ age: int
│  ├─ gender: str (Male/Female/Other)
│  ├─ country: str
│  └─ city: str
├─ Socioeconomic:
│  ├─ education_level: str
│  ├─ employment_status: str
│  ├─ annual_income_usd: float
│  ├─ marital_status: str
│  └─ children_count: int
├─ Addiction Habits:
│  ├─ smokes_per_day: int
│  ├─ drinks_per_week: int
│  ├─ age_started_smoking: int
│  ├─ age_started_drinking: int
│  ├─ attempts_to_quit_smoking: int
│  └─ attempts_to_quit_drinking: int
└─ Health & Support:
   ├─ has_health_issues: bool
   ├─ mental_health_status: str
   ├─ exercise_frequency: str
   ├─ diet_quality: str
   ├─ sleep_hours: float
   ├─ bmi: float
   ├─ social_support: str
   └─ therapy_history: str
```

## Performance Metrics

```
Operation              Typical Time    Bottleneck
────────────────────────────────────────────────
App startup            2-3 seconds     Streamlit init
Data load              <100ms          CSV→DataFrame
Search (regex)         <50ms           String matching
Statistics calc        <50ms           Pandas calc
API call               1-5 seconds     Network latency
Response display       <100ms          UI render
────────────────────────────────────────────────
Average response       2-7 seconds     API wait time
```

---

This architecture ensures:

- ✅ Modular code (easy to modify)
- ✅ Clear separation of concerns
- ✅ Scalable deployment options
- ✅ Good performance on standard hardware
