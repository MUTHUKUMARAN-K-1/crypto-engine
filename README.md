# Crypto Regime Intelligence Engine

<p align="center">
  <strong>🚀 AI-Powered Market Regime Detection & Tradability Scoring</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python" alt="Python">
  <img src="https://img.shields.io/badge/FastAPI-0.109-green?style=flat-square&logo=fastapi" alt="FastAPI">
  <img src="https://img.shields.io/badge/ML-scikit--learn-orange?style=flat-square&logo=scikit-learn" alt="scikit-learn">
  <img src="https://img.shields.io/badge/Data-CoinGecko-yellow?style=flat-square" alt="CoinGecko">
</p>

---

## 🎯 What Problem This Solves

Cryptocurrency markets are notoriously volatile and unpredictable. Traders and investors need to quickly understand:

1. **What regime is the market in?** - Is it trending, ranging, or in a high-risk state?
2. **Is now a good time to trade?** - What's the tradability score for a specific asset?
3. **Why is the market behaving this way?** - What factors are driving current conditions?

This engine provides **machine learning-powered answers** to these questions using real-time data from CoinGecko.

---

## 🧠 Why CoinGecko is Essential

CoinGecko provides:

- **Real-time price data** for 13,000+ cryptocurrencies
- **Historical OHLC data** for volatility analysis
- **Volume and market cap** for liquidity assessment
- **Free tier API** accessible without authentication

Without reliable market data, ML models cannot make accurate predictions. CoinGecko is the foundation of this intelligence system.

---

## 🤖 How AI is Used

### Regime Classification (Random Forest)

The regime classifier uses a **Random Forest model** trained on market pattern features:

| Feature Category | Metrics Used |
|-----------------|--------------|
| Volatility | ATR, rolling std dev, spike rate, regime (expanding/contracting) |
| Correlation | Cross-asset correlation, beta to BTC, correlation regime |
| Liquidity | Volume/market cap ratio, stability index, market depth proxy |

**Output:** TREND / RANGE / HIGH-RISK with confidence score

### Tradability Scoring (Gradient Boosting)

The risk model uses **Gradient Boosting Regression** to predict a 0-100 tradability score:

- Considers all volatility, correlation, and liquidity features
- Incorporates the detected regime as a feature
- Outputs risk level (LOW/MEDIUM/HIGH) based on score thresholds

### Explainable AI

Every prediction includes a **human-readable explanation** generated from:
- Feature importances from the ML models
- Template-based natural language generation
- Dynamic content based on metric values

---

## 🏗️ Architecture

```
crypto-regime-engine/
│
├── app/
│   ├── main.py                # FastAPI entry point
│   ├── config.py              # Environment configuration
│   │
│   ├── api/
│   │   ├── routes.py          # REST API endpoints
│   │   └── schemas.py         # Pydantic models
│   │
│   ├── data/
│   │   ├── coingecko_client.py  # CoinGecko API wrapper
│   │   └── data_cache.py        # TTL caching layer
│   │
│   ├── features/
│   │   ├── volatility.py      # ATR, std dev, spikes
│   │   ├── correlation.py     # Cross-asset correlation
│   │   └── liquidity.py       # Volume & stability
│   │
│   ├── models/
│   │   ├── regime_model.py    # Random Forest classifier
│   │   └── risk_model.py      # Gradient Boosting regressor
│   │
│   ├── intelligence/
│   │   ├── regime_engine.py   # Main orchestrator
│   │   └── explanation.py     # AI explanations
│   │
│   ├── utils/
│   │   ├── logger.py          # Structured logging
│   │   └── helpers.py         # Utility functions
│   │
│   └── tests/
│       └── test_engine.py     # Unit & integration tests
│
├── requirements.txt
├── .env.example
├── run.sh / run.bat
└── README.md
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- pip package manager

### Installation

```bash
# Clone or navigate to project
cd crypto-regime-engine

# Windows
run.bat

# Linux/macOS
chmod +x run.sh
./run.sh
```

The script will:
1. Create a virtual environment
2. Install dependencies
3. Start the FastAPI server

### Manual Installation

```bash
# Create virtual environment
python -m venv venv

# Activate
# Windows: venv\Scripts\activate
# Linux/macOS: source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
cp .env.example .env

# Run server
python -m uvicorn app.main:app --reload --port 8000
```

---

## 📡 API Endpoints

### Health Check

```bash
GET /health
```

```json
{
  "status": "healthy",
  "components": {
    "coingecko_api": "connected",
    "regime_classifier": "ready",
    "risk_model": "ready"
  }
}
```

### Market Regime Detection

```bash
GET /regime?assets=btc,eth,sol
```

```json
{
  "regime": "TREND",
  "confidence": 0.82,
  "regime_probabilities": {
    "TREND": 0.82,
    "RANGE": 0.12,
    "HIGH-RISK": 0.06
  },
  "metrics": {
    "volatility": "Moderate volatility (45.2% annualized, expanding)",
    "correlation": "Diverging (avg: 0.45)",
    "liquidity": "Strong liquidity and stability (scores: 72, 68)"
  },
  "explanation": "Market is in a trending phase with bullish momentum. Volatility is expanding, indicating strengthening directional movement."
}
```

### Tradability Score

```bash
GET /tradability?asset=btc
```

```json
{
  "asset": "BTC",
  "tradability_score": 78,
  "risk_level": "LOW",
  "current_regime": "TREND",
  "reasoning": "Conditions are favorable for trading with controlled risk. Strong liquidity supports efficient trade execution.",
  "market_data": {
    "current_price": 42150.00,
    "price_change_24h": 2.35,
    "volume_24h": 28500000000
  }
1.  **Clone the Repo**
    ```bash
    git clone https://github.com/MUTHUKUMARAN-K-1/crypto-engine.git
    cd crypto-engine
    ```

2.  **Run the Engine** (Windows)
    Double-click `run.bat` 
    *or run in terminal:*
    ```cmd
    run.bat
    ```
    *This script automatically creates the virtual environment and installs dependencies.*

3.  **Access Dashboard**
    Open your browser to: `http://localhost:8000/dashboard`

---

## 🔧 Configuration

The app works out-of-the-box (Free Tier). To enable advanced AI explanations, rename `.env.example` to `.env` and add your key:

```ini
# .env
OPENROUTER_API_KEY=your_key_here
OPENROUTER_MODEL=deepseek/deepseek-r1-distill-llama-70b:free
```

## 🤝 Contributing

Built for the **WEEX Alpha Awakens Hackathon**. 
Pull requests are welcome!

## 📜 License

MIT License. See [LICENSE](LICENSE) for details.

## 📖 API Documentation

Once running, access interactive docs at:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

---

## 🧪 Running Tests

```bash
# With startup script
./run.sh --test

# Or manually
python -m pytest app/tests/ -v
```

---

## ⚙️ Configuration

Edit `.env` file:

```env
# CoinGecko API (optional, for higher rate limits)
COINGECKO_API_KEY=your_api_key_here

# Cache TTL in seconds
CACHE_TTL=300

# Logging level
LOG_LEVEL=INFO
```

---

## 🔮 WEEX-Ready Extension Points

This engine is designed for future integration with WEEX trading:

1. **Signal Generation**: Regime + tradability outputs can trigger trade signals
2. **Position Sizing**: Risk level maps to position size multipliers
3. **Entry/Exit Rules**: Regime changes can trigger strategy switches

---

## 📊 ML Model Details

### Regime Classifier

| Parameter | Value |
|-----------|-------|
| Algorithm | Random Forest |
| Estimators | 100 |
| Max Depth | 10 |
| Training | Synthetic + live calibration |

### Risk Model

| Parameter | Value |
|-----------|-------|
| Algorithm | Gradient Boosting |
| Estimators | 100 |
| Learning Rate | 0.1 |
| Max Depth | 5 |

---

## 📝 License

MIT License - See LICENSE file for details.

---

<p align="center">
  Built for <strong>Hackathon 2026</strong> 🏆
</p>
