# Autonomous AI Trading System

A sophisticated multi-agent trading simulation where 4 AI traders with distinct personalities autonomously research markets, make trading decisions, and execute trades in real-time.

## Overview

This project demonstrates advanced AI agent coordination using the Model Context Protocol (MCP) to create autonomous traders that:
- Research financial markets through web scraping
- Maintain persistent memory via knowledge graphs
- Execute trades based on individual strategies
- Provide real-time monitoring through a web dashboard

## Architecture

### Core Components
- **4 AI Traders**: Warren (Conservative), George (Aggressive), Ray (Systematic), Cathie (Innovation)
- **1 Research Agent**: Provides market intelligence to all traders
- **6 MCP Servers**: Specialized services for different functionalities
- **Real-time Dashboard**: Live portfolio monitoring and activity tracking

### System Flow
```
Trading Floor → Traders → Research Agent → MCP Servers → External APIs
                ↓
        Portfolio Updates → Real-time Dashboard
```

## Features

- **Multi-Agent Trading**: 4 autonomous traders with unique strategies
- **Real-time Market Data**: Integration with Polygon.io API
- **Intelligent Research**: Automated web scraping and analysis
- **Persistent Memory**: LibSQL-powered knowledge graphs
- **Live Monitoring**: Gradio dashboard with portfolio tracking
- **Push Notifications**: Trade alerts via Pushover
- **Fault Tolerance**: Graceful API fallbacks and error handling

## Tech Stack

- **Language**: Python (async/await)
- **AI Models**: Multiple LLMs via OpenRouter API
- **Framework**: OpenAI Agents SDK with MCP protocol
- **Web Interface**: Gradio with Plotly charts
- **Market Data**: Polygon.io API
- **Database**: LibSQL for knowledge graphs
- **Notifications**: Pushover API

## Project Structure

```
├── trading_floor.py          # Main orchestrator and scheduler
├── traders.py               # Trader agent implementation
├── accounts_server.py       # Portfolio management MCP server
├── market_server.py         # Market data MCP server
├── push_server.py          # Notification MCP server
├── market.py               # Market data integration
├── templates.py            # AI prompt templates
├── mcp_params.py           # MCP server configuration
├── app.py                  # Gradio web dashboard
└── accounts.py             # Account data layer
```

## Setup Instructions

### 1. Environment Setup
```bash
# Clone the repository
git clone <repository-url>
cd autonomous-trading-system

# Install dependencies
pip install -r requirements.txt
```

### 2. Environment Variables
Create a `.env` file with the following:
```bash
# Required
OPENAI_API_KEY=sk-or-v1-xxx  # OpenRouter API key

# Optional - Market Data
POLYGON_API_KEY=your_polygon_key
POLYGON_PLAN=free|paid|realtime

# Optional - Notifications
PUSHOVER_USER=your_pushover_user
PUSHOVER_TOKEN=your_pushover_token

# Optional - Configuration
RUN_EVERY_N_MINUTES=60
RUN_EVEN_WHEN_MARKET_IS_CLOSED=false
USE_MANY_MODELS=false
```

### 3. API Keys Setup

#### OpenRouter (Required)
1. Visit [OpenRouter.ai](https://openrouter.ai/keys)
2. Create an account and generate API key
3. Add to `.env` as `OPENAI_API_KEY`

#### Polygon.io (Optional)
1. Sign up at [Polygon.io](https://polygon.io/)
2. Get free or paid API key
3. Add to `.env` as `POLYGON_API_KEY`

#### Pushover (Optional)
1. Create account at [Pushover.net](https://pushover.net/)
2. Get user key and create application for token
3. Add both to `.env`

## Usage

### Running the Trading System
```bash
# Start the autonomous trading system
python trading_floor.py
```

### Launching the Web Dashboard
```bash
# In a separate terminal
python app.py
```

### Individual Components
```bash
# Test individual MCP servers
python accounts_server.py
python market_server.py
python push_server.py
```

## MCP Servers

### Custom MCP Servers
1. **Accounts Server** (`accounts_server.py`)
   - Portfolio management
   - Trade execution
   - Balance tracking

2. **Market Server** (`market_server.py`)
   - Stock price lookup
   - Fallback pricing system

3. **Push Server** (`push_server.py`)
   - Trade notifications
   - System alerts

### External MCP Servers
1. **Polygon MCP**: Advanced market data (when API key provided)
2. **Fetch MCP**: Web scraping capabilities
3. **Memory MCP**: Knowledge graph storage

## Configuration

### Trader Personalities
- **Warren (Patience)**: Conservative, value-focused investing
- **George (Bold)**: Aggressive, high-risk strategies  
- **Ray (Systematic)**: Data-driven, methodical approach
- **Cathie (Innovation)**: Technology and growth-focused

### Market Data Tiers
- **Free**: End-of-day prices with random fallback
- **Paid**: 15-minute delayed real-time data
- **Realtime**: Live market data with advanced indicators

## Monitoring

The Gradio dashboard provides:
- Live portfolio values and P&L
- Interactive performance charts
- Real-time activity logs
- Holdings and transaction tables
- Color-coded system status

Access at: `http://localhost:7860` (default Gradio port)

## Error Handling

- **API Failures**: Automatic fallback to alternative data sources
- **Individual Trader Errors**: System continues with remaining traders
- **Network Issues**: Graceful degradation with cached data
- **Rate Limits**: Built-in retry logic and request spacing

## Development

### Adding New Traders
1. Modify `names` and `lastnames` lists in `trading_floor.py`
2. Update model configurations
3. Add corresponding account initialization

### Custom MCP Servers
1. Create new server file following existing patterns
2. Add to `mcp_params.py` configuration
3. Update trader or researcher server lists

### New AI Models
1. Update `model_names` in `trading_floor.py`
2. Ensure OpenRouter API compatibility
3. Test with different trader personalities

## Troubleshooting

### Common Issues
1. **Missing API Keys**: Check `.env` file configuration
2. **MCP Server Errors**: Verify server startup in logs
3. **Model Failures**: Check OpenRouter API key and credits
4. **Market Data Issues**: Verify Polygon.io API key and plan

### Debug Mode
```bash
# Run with debug logging
python -u trading_floor.py
```

## Contributing

1. Fork the repository
2. Create feature branch
3. Implement changes with tests
4. Submit pull request

## License

This project is for educational and research purposes. Please ensure compliance with all API terms of service and financial regulations in your jurisdiction.

## Disclaimer

This is a simulation system for educational purposes only. Not intended for actual financial trading or investment advice. Use of real market data and trading APIs should comply with all applicable terms of service and regulations.