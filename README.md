<div align="center">

# Hi, Tirth Chankeshwara here

### *Machine learning, GenAI apps and data dashboards*

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&amp;size=19&amp;pause=1100&amp;color=6366F1&amp;center=true&amp;vCenter=true&amp;width=640&amp;lines=Full-Stack+GenAI+%26+RAG+Applications;Machine+Learning+with+Real+Evaluation;Interactive+Dashboards+with+Streamlit+%26+Next.js;I+build+projects+that+end+in+something+you+can+use" alt="Typing animation summarizing Tirth's focus areas" />
</p>

<p align="center">
  <a href="https://tirthchankeshwara.vercel.app">
    <img src="https://img.shields.io/badge/Portfolio-Live_Site-6366F1?style=for-the-badge&logo=vercel&logoColor=white" alt="Live Portfolio" />
  </a>
  <a href="https://smarthire-ai-sigma.vercel.app">
    <img src="https://img.shields.io/badge/SmartHire_AI-Live_App-0F766E?style=for-the-badge&logo=rocket&logoColor=white" alt="SmartHire AI Live App" />
  </a>
  <a href="https://github.com/tirthch25?tab=repositories">
    <img src="https://img.shields.io/badge/Repositories-16_Public-181717?style=for-the-badge&logo=github&logoColor=white" alt="16 Public Repositories" />
  </a>
</p>

<p align="center">
  <a href="#featured-projects"><strong>Featured Projects</strong></a> ·
  <a href="#results--visuals"><strong>Results &amp; Visuals</strong></a> ·
  <a href="#tech-stack"><strong>Tech Stack</strong></a> ·
  <a href="#more-work"><strong>More Work</strong></a> ·
  <a href="#activity"><strong>Activity</strong></a>
</p>

</div>

---

<table>
  <tr>
    <td width="33%" align="center" valign="top">
      <h3>GenAI &amp; RAG</h3>
      <p>Grounded document Q&amp;A, OCR fallback, vector embeddings, and multi-step LLM pipelines with Gemini and Ollama.</p>
    </td>
    <td width="33%" align="center" valign="top">
      <h3>ML &amp; Forecasting</h3>
      <p>Deduplication, leakage-free pipelines, ablation checks, explainability, and time-series demand forecasting.</p>
    </td>
    <td width="33%" align="center" valign="top">
      <h3>Usable Apps</h3>
      <p>Shipping models behind FastAPI, Next.js, Docker, and Streamlit interfaces rather than stopping at notebooks.</p>
    </td>
  </tr>
</table>

---

## Featured Projects

*Ordered by scope, engineering depth, and end-to-end completeness.*

### 1. [SmartHire AI](https://github.com/tirthch25/SmartHire-AI) &nbsp; ![Live](https://img.shields.io/badge/Live-Vercel-000000?style=flat-square&logo=vercel&logoColor=white) ![CI](https://img.shields.io/github/actions/workflow/status/tirthch25/SmartHire-AI/ci.yml?branch=main&style=flat-square&label=CI)

> Full-stack ATS resume analyzer, semantic job matcher, interview assistant, and cover letter generator ([open live app](https://smarthire-ai-sigma.vercel.app)).

- Weighted ATS scoring engine, PDF/DOCX resume parsing, semantic matching via vector embeddings, tailored Q&A, and cover letters.
- Full backend/frontend stack with Docker, Alembic migrations, Redis/Celery workers, Supabase/pgvector, and GitHub Actions CI.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![Next.js](https://img.shields.io/badge/Next.js_16-000000?style=flat-square&logo=nextdotjs&logoColor=white)
![React](https://img.shields.io/badge/React_19-61DAFB?style=flat-square&logo=react&logoColor=black)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL_%2B_pgvector-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini_2.5_Flash-4285F4?style=flat-square&logo=googlegemini&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)

---

### 2. [NetGuard — Network Intrusion Detection System](https://github.com/tirthch25/NetGuard-Machine-Learning-Based-Network-Intrusion-Detection-System) &nbsp; ![XGBoost](https://img.shields.io/badge/Test_F1-0.9994-189AB4?style=flat-square) ![Recall](https://img.shields.io/badge/Recall-99.98%25-0F766E?style=flat-square)

> End-to-end binary network-flow classifier on the CSE-CIC-IDS2018 benchmark with a local Streamlit batch-prediction dashboard.

- Cleaned **3.14M raw flow records** to **2.09M unique flows** (removed 1.05M exact duplicates before splitting) and ran a `Dst Port` ablation test.
- Compared 4 models on a stratified split; **XGBoost** achieved **99.98% recall**, **0.023% false alarm rate**, and **11 missed attacks** out of 57,581 on the untouched test set.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-189AB4?style=flat-square)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)

---

### 3. [AI-Powered Weather-Resilient Crop Advisor](https://github.com/tirthch25/AI-Powered-Weather-Resilient-Crop-Advisor) &nbsp; ![Coverage](https://img.shields.io/badge/Coverage-195_Countries-2563EB?style=flat-square) ![Streaming](https://img.shields.io/badge/Pipeline-SSE_Streaming-6366F1?style=flat-square)

> Global agricultural advisory web app powered by live weather APIs, historical climatology, and local/cloud LLM agents.

- 5-step streaming pipeline combining **Open-Meteo** live & 2-year archive weather, **NOAA CPC ONI** climate signals, and **LLaMA 3.2 (Ollama)** / **Gemini** with Search Grounding.
- Dynamically enriches location coordinates, soil profiles, market prices, and ranked crop recommendations without static regional tables.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-000000?style=flat-square&logo=ollama&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini-4285F4?style=flat-square&logo=googlegemini&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)

---

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>4. <a href="https://github.com/tirthch25/DocuQuery-Document-Q-A-Chatbot-with-Page-Citations">DocuQuery</a></h3>
      <p>Locally hosted multi-PDF RAG chatbot with <strong>Gemini Vision OCR fallback</strong>, <code>all-MiniLM-L6-v2</code> embeddings, SHA-256 persistent index caching (<code>JSON</code>/<code>NPZ</code>), multi-turn memory, exact file/page citations, and grounded refusal.</p>
      <p>
        <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
        <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit" />
        <img src="https://img.shields.io/badge/Gemini-4285F4?style=flat-square&logo=googlegemini&logoColor=white" alt="Gemini" />
        <img src="https://img.shields.io/badge/MiniLM-FFD21E?style=flat-square&logo=huggingface&logoColor=black" alt="Hugging Face Embeddings" />
      </p>
    </td>
    <td width="50%" valign="top">
      <h3>5. <a href="https://github.com/tirthch25/StockSense-Sales-Forecasting-and-Restock-Alert-Dashboard">StockSense</a></h3>
      <p>Locally hosted retail dashboard storing <strong>30,702 synthetic sales rows</strong> (15 products, 42 pack-size SKUs) in SQLite, running a leak-free <strong>30-day Random Forest forecast</strong> (beats 7-day average on <strong>32/42 SKUs</strong>), and flagging 7-day restock alerts.</p>
      <p>
        <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
        <img src="https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white" alt="SQLite" />
        <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white" alt="scikit-learn" />
        <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit" />
      </p>
    </td>
  </tr>
  <tr>
    <td colspan="2" valign="top">
      <h3>6. <a href="https://github.com/tirthch25/fake-news-credibility-analyzer">Fake News Credibility Analyzer</a></h3>
      <p>Explainable NLP classifier distinguishing real vs. fake news with TF-IDF (unigrams &amp; bigrams) and Logistic Regression (<strong>~94–96% accuracy</strong> reported in repo), surfacing word-level prediction contributions inside a Streamlit app.</p>
      <p>
        <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
        <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white" alt="scikit-learn" />
        <img src="https://img.shields.io/badge/NLTK-154F5B?style=flat-square" alt="NLTK" />
        <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit" />
      </p>
    </td>
  </tr>
</table>

---

## Results & Visuals

*Real evaluation outputs pulled directly from my repositories.*

<table>
  <tr>
    <td width="50%" align="center" valign="top">
      <a href="https://github.com/tirthch25/NetGuard-Machine-Learning-Based-Network-Intrusion-Detection-System">
        <img src="https://raw.githubusercontent.com/tirthch25/NetGuard-Machine-Learning-Based-Network-Intrusion-Detection-System/main/reports/test_confusion_matrix.png" width="100%" alt="NetGuard XGBoost final test confusion matrix" />
      </a>
      <br />
      <sub><strong>NetGuard</strong> — XGBoost test confusion matrix (F1 = 0.9994, Recall = 0.9998)</sub>
    </td>
    <td width="50%" align="center" valign="top">
      <a href="https://github.com/tirthch25/NetGuard-Machine-Learning-Based-Network-Intrusion-Detection-System">
        <img src="https://raw.githubusercontent.com/tirthch25/NetGuard-Machine-Learning-Based-Network-Intrusion-Detection-System/main/reports/model_comparison.png" width="100%" alt="NetGuard validation comparison across 4 supervised ML models" />
      </a>
      <br />
      <sub><strong>NetGuard</strong> — Validation comparison across 4 supervised ML models</sub>
    </td>
  </tr>
</table>

<p align="center">
  <a href="https://github.com/tirthch25/AI-Powered-Weather-Resilient-Crop-Advisor">
    <img src="https://raw.githubusercontent.com/tirthch25/AI-Powered-Weather-Resilient-Crop-Advisor/main/agri_crop_recommendation/models/crop_suitability/feature_importance.png" width="70%" alt="Weather-Resilient Crop Advisor feature importance chart" />
  </a>
  <br />
  <sub><strong>Weather-Resilient Crop Advisor</strong> — Crop suitability model feature importance</sub>
</p>

---

## Tech Stack

<div align="center">

### Languages
<img src="https://skillicons.dev/icons?i=py,ts,js,html,css&theme=dark" height="44" alt="Python, TypeScript, JavaScript, HTML, and CSS logos" />

### AI, ML & Data
<p>
  <img src="https://skillicons.dev/icons?i=sklearn,pytorch&theme=dark" height="44" alt="scikit-learn and PyTorch logos" />
</p>
<p>
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas" />
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy" />
  <img src="https://img.shields.io/badge/XGBoost-189AB4?style=for-the-badge" alt="XGBoost" />
  <img src="https://img.shields.io/badge/NLTK-154F5B?style=for-the-badge" alt="NLTK" />
  <img src="https://img.shields.io/badge/SHAP-4B5563?style=for-the-badge" alt="SHAP" />
  <img src="https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge" alt="Matplotlib" />
  <img src="https://img.shields.io/badge/Seaborn-4C72B0?style=for-the-badge" alt="Seaborn" />
  <img src="https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter" />
  <img src="https://img.shields.io/badge/Gemini_API-4285F4?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Gemini API" />
  <img src="https://img.shields.io/badge/Ollama-000000?style=for-the-badge&logo=ollama&logoColor=white" alt="Ollama" />
  <img src="https://img.shields.io/badge/SentenceTransformers-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="SentenceTransformers" />
  <img src="https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge" alt="Power BI" />
</p>

### Apps, Databases & Cloud
<p>
  <img src="https://skillicons.dev/icons?i=fastapi,nextjs,react,tailwind,postgres,sqlite,redis,supabase,docker,vercel,githubactions&theme=dark" height="44" alt="FastAPI, Next.js, React, Tailwind CSS, PostgreSQL, SQLite, Redis, Supabase, Docker, Vercel, and GitHub Actions logos" />
</p>
<p>
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit" />
  <img src="https://img.shields.io/badge/Celery-37814A?style=for-the-badge&logo=celery&logoColor=white" alt="Celery" />
</p>

</div>

---

## More Work

| Project | What it does | Stack |
| --- | --- | --- |
| **[Portfolio Website](https://github.com/tirthch25/Tirth-Chankeshwara-Portfolio)** · [live](https://tirthchankeshwara.vercel.app) | Personal developer portfolio deployed on Vercel. | TypeScript · Vercel |
| **[EdTech Student Churn](https://github.com/tirthch25/EdTech-Student-Churn)** | Early-warning student dropout prediction on OULAD with Logistic Regression, Random Forest, SHAP explainability, and Power BI. | Python · SHAP · Power BI |
| **[What-If Skill Investment Analyzer](https://github.com/tirthch25/What-If-Skill-Investment-Analyzer)** | Decision-support analytics simulating 3, 6, and 12-month skill ROI and skill combinations. | Python · Pandas · Power BI |
| **[Loan Approval Prediction](https://github.com/tirthch25/Loan-Approval-Prediction-Using-Machine-Learning)** | Classification and regression notebooks predicting loan approval status and approved loan amount. | Python · Jupyter · ML |

---

## Activity

| Snapshot | Value | Primary Language | Repos |
| --- | --- | --- | --- |
| Public repositories | **16** | Jupyter Notebook | **7** |
| Stars earned | **0** | Python | **4** |
| Followers | **1** | TypeScript | **1** |
| Live contribution graph | [View on GitHub](https://github.com/tirthch25?tab=overview) | HTML / CSS / Other | **4** |

---

<p align="center">
  <sub>Thanks for visiting — explore the repositories above to see code, notebooks, and live demos.</sub>
</p>
