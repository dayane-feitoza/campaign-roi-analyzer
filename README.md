# 💰 Campaign ROI Analyzer

**Measure what matters. Predict what works. Optimize where you spend.**

> Analyze marketing campaign performance across 8 channels, find your best-performing combinations, and use Machine Learning to predict ROAS before spending a single real.

---

## 🎯 What This Does

| Module | What it does | Business impact |
|--------|-------------|-----------------|
| **ROI Analysis** | Calculates ROAS, CPA, CTR, and ROI across channels, objectives, and creatives | Know exactly where your money is working |
| **Channel Benchmarks** | Compares all channels side-by-side with visual rankings | Reallocate budget from losers to winners |
| **Creative Analysis** | Identifies which ad formats drive the best results | Stop guessing, start testing with data |
| **Performance Predictor** | ML model that predicts campaign ROAS before launch | Invest with confidence, not hope |
| **Budget Optimizer** | Suggests optimal budget allocation based on predicted returns | Maximize ROI across your entire media mix |

---

## 📊 Sample Output

### Channel ROI — ROAS, CPA & Spend vs Revenue
![Channel ROI](outputs/channel_roi.png)

### Campaign Objective Performance
![Objective Performance](outputs/objective_performance.png)

### Creative Type Analysis
![Creative Performance](outputs/creative_performance.png)

### Spend & Revenue Timeline
![Spend Timeline](outputs/spend_timeline.png)

### ML Prediction Analysis
![Prediction Analysis](outputs/prediction_analysis.png)

---

## 🚀 Quick Start

```bash
# 1. Clone the repo
git clone https://github.com/dayane-feitoza/campaign-roi-analyzer.git
cd campaign-roi-analyzer

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the full pipeline
python main.py
```

---

## 📂 Project Structure

```
campaign-roi-analyzer/
├── main.py                          # Run the full pipeline
├── requirements.txt                 # Dependencies
├── data/
│   ├── generate_data.py             # Generates 80 campaigns + daily metrics
│   ├── campaigns.csv                # Campaign-level data
│   └── daily_metrics.csv            # 1,700+ daily performance records
├── src/
│   ├── roi_analysis.py              # ROI, ROAS, CPA analysis engine
│   └── campaign_predictor.py        # ML performance predictor
├── outputs/
│   ├── channel_roi.png              # ROAS + CPA + Spend vs Revenue
│   ├── objective_performance.png    # Performance by campaign objective
│   ├── creative_performance.png     # Creative type comparison
│   ├── spend_timeline.png           # Weekly spend & revenue trends
│   ├── prediction_analysis.png      # 4-panel ML analysis
│   └── scored_campaigns.csv         # Campaigns with predicted ROAS
└── README.md
```

---

## 🔍 How It Works

### Marketing Metrics Calculated

| Metric | Formula | Why it matters |
|--------|---------|----------------|
| **ROAS** | Revenue ÷ Spend | For every R$1 spent, how much comes back? |
| **ROI** | (Revenue - Spend) ÷ Spend × 100 | Net profit percentage |
| **CPA** | Spend ÷ Conversions | How much each customer acquisition costs |
| **CTR** | Clicks ÷ Impressions × 100 | Ad relevance and appeal |
| **Conversion Rate** | Conversions ÷ Clicks × 100 | Landing page and offer effectiveness |

### Channels Analyzed

Google Ads, Facebook Ads, Instagram Ads, TikTok Ads, LinkedIn Ads, Email Marketing, YouTube Ads, and Twitter/X Ads — each with realistic performance baselines.

### ML Performance Predictor

A Gradient Boosting model trained on campaign configuration features (channel, objective, audience, creative type, budget, duration) to predict expected ROAS. Outputs include budget reallocation recommendations that show exactly where to shift investment.

---

## 🛠️ Using Your Own Data

### campaigns.csv

| Column | Type | Description |
|--------|------|-------------|
| `campaign_id` | string | Unique identifier |
| `channel` | string | Marketing channel |
| `objective` | string | Campaign goal |
| `creative_type` | string | Ad format used |
| `total_spend` | float | Amount spent (R$) |
| `impressions` | int | Total impressions |
| `clicks` | int | Total clicks |
| `conversions` | int | Total conversions |
| `revenue` | float | Revenue generated (R$) |
| `ctr_pct` | float | Click-through rate (%) |
| `cpc` | float | Cost per click (R$) |
| `quality_score` | float | Ad quality score (1-10) |

---

## 🔗 Related Projects

- [Customer Intelligence Suite](https://github.com/dayane-feitoza/customer-intelligence-suite) — RFM segmentation & lead scoring
- [Customer Lifecycle Analytics](https://github.com/dayane-feitoza/customer-lifecycle-analytics) — Journey mapping, cohorts & churn prediction

---

## 📈 Next Steps & Roadmap

- [ ] Attribution modeling (multi-touch)
- [ ] A/B test statistical significance calculator
- [ ] Automated anomaly detection on daily metrics
- [ ] Interactive Streamlit dashboard
- [ ] Integration with Google/Meta Ads APIs

---

## 🧰 Tech Stack

- **Python 3.10+**
- **Pandas** — data manipulation
- **Scikit-learn** — machine learning
- **Matplotlib & Seaborn** — visualizations
- **NumPy** — numerical computing

---

## 👤 Author

**Dayane Feitoza** — [GitHub](https://github.com/dayane-feitoza)

Data-driven strategist focused on customer intelligence, marketing analytics, and growth through data science.

---

## 📄 License

MIT License — feel free to use, modify, and share.
