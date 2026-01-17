from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from app.api.routes import router
from app.api.novelty_routes import novelty_router
from app.config import settings
from app.utils.logger import app_logger

# Get the frontend directory path
FRONTEND_DIR = Path(__file__).parent.parent / "frontend"


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan handler for startup and shutdown events.
    """
    # Startup
    app_logger.info("=" * 50)
    app_logger.info("Crypto Regime Intelligence Engine Starting...")
    app_logger.info(f"Log Level: {settings.log_level}")
    app_logger.info(f"CoinGecko API: {settings.coingecko_base_url}")
    app_logger.info(f"Cache TTL: {settings.cache_ttl}s")
    app_logger.info(f"Frontend Dir: {FRONTEND_DIR}")
    app_logger.info("=" * 50)
    
    # Initialize models (they self-initialize on import, but log it)
    from app.models.regime_model import regime_classifier
    from app.models.risk_model import risk_model
    
    app_logger.info(f"Regime Classifier: {'ready' if regime_classifier.is_trained else 'not trained'}")
    app_logger.info(f"Risk Model: {'ready' if risk_model.is_trained else 'not trained'}")
    
    # Log novelty features
    app_logger.info("Advanced AI Features: Multi-Timeframe, Sentiment, LSTM Prediction, Whale Tracking")
    
    app_logger.info("Application ready to serve requests")
    app_logger.info(f"Dashboard: http://localhost:{settings.port}")
    app_logger.info(f"API Docs: http://localhost:{settings.port}/docs")
    
    yield
    
    # Shutdown
    app_logger.info("Crypto Regime Intelligence Engine Shutting Down...")
    app_logger.info("Cleanup complete")


# Create FastAPI application
app = FastAPI(
    title="Crypto Regime Intelligence Engine",
    description="""
## AI-Powered Cryptocurrency Market Intelligence

This API provides machine learning-based market regime detection and tradability scoring 
for cryptocurrency assets using real-time data from CoinGecko.

### Key Features

- **Market Regime Detection**: Classify market conditions as TREND, RANGE, or HIGH-RISK
- **Tradability Scoring**: Get 0-100 scores indicating trading favorability
- **Explainable AI**: Human-readable explanations for all predictions
- **Multi-Asset Analysis**: Analyze correlations across multiple cryptocurrencies

### Advanced AI Features (Hackathon Novelties)

- **Multi-Timeframe Analysis**: Regime detection across 1W/2W/1M/3M scales with confluence scoring
- **CryptoBERT Sentiment**: NLP-based crypto sentiment analysis
- **LSTM Regime Prediction**: Predict regime transitions 24-72 hours ahead
- **Whale Tracking**: On-chain whale movement analysis
- **Adaptive Position Sizing**: AI-powered position recommendations

### Data Sources

All data is sourced from CoinGecko's API, including:
- Price history and OHLC data
- Trading volume
- Market capitalization

### ML Models

- **Regime Classifier**: Random Forest trained on volatility, correlation, and liquidity patterns
- **Risk Model**: Gradient Boosting for tradability scoring
- **LSTM Predictor**: Deep learning for regime transition forecasting
- **CryptoBERT**: Transformer model for crypto sentiment analysis
    """,
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(router)
app.include_router(novelty_router)

# Serve frontend static files
if FRONTEND_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(FRONTEND_DIR)), name="static")
    
    @app.get("/dashboard", include_in_schema=False)
    async def serve_dashboard():
        """Serve the frontend dashboard."""
        return FileResponse(FRONTEND_DIR / "index.html")
    
    @app.get("/app.js", include_in_schema=False)
    async def serve_js():
        """Serve the frontend JavaScript."""
        return FileResponse(FRONTEND_DIR / "app.js", media_type="application/javascript")
    
    @app.get("/styles.css", include_in_schema=False)
    async def serve_css():
        """Serve the frontend CSS."""
        return FileResponse(FRONTEND_DIR / "styles.css", media_type="text/css")


# Main entry point for running with `python -m app.main`
if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=True,
        log_level=settings.log_level.lower()
    )
