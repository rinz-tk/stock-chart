# Stock Price Viewer

A Streamlit web application for viewing 7-day stock price history with interactive charts.

## Features

- 📈 Interactive stock price charts showing 7 trading days
- 📊 Real-time stock metrics (current price, daily high/low, volume)
- 🔍 Search any stock symbol (AAPL, GOOGL, TSLA, etc.)
- ⚡ Fast data loading with error handling
- 🎯 Trading days only (excludes weekends)

## Setup

### Prerequisites

- Python 3.10.22
- Twelve Data API key (free at [twelvedata.com](https://twelvedata.com/))

### Local Installation

1. **Clone and navigate to the project:**
```bash
cd your-project-directory
```

2. **Create virtual environment:**
```bash
python3.10 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -e .
```

4. **Set up API key (choose one method):**

#### Method 1: .env file (Recommended)
```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your API key
TWELVE_DATA_API_KEY=your_actual_api_key_here
```

#### Method 2: Environment variable
```bash
export TWELVE_DATA_API_KEY=your_actual_api_key_here
```

#### Method 3: System environment
Add to your shell profile (`~/.bashrc`, `~/.zshrc`):
```bash
export TWELVE_DATA_API_KEY=your_actual_api_key_here
```

### Running the App

```bash
streamlit run app.py --server.port 5000
```

Then open: http://localhost:5000

## Usage

1. Enter a stock symbol (e.g., AAPL, GOOGL, TSLA)
2. Click "Get Data" or press Enter
3. View the interactive chart and metrics
4. Expand "Raw Data" to see the detailed table

## API Key Setup

Get your free API key:
1. Visit [twelvedata.com](https://twelvedata.com/)
2. Create a free account
3. Get your API key from the dashboard
4. Free plan includes 800 API calls per day

## Troubleshooting

**Import Error (numpy.dtype size changed):**
- Delete your virtual environment and recreate it
- The version constraints in pyproject.toml prevent this issue

**API Key Issues:**
- Verify your API key is correct
- Check that .env file is in the project root
- Ensure .env is not committed to git (it's in .gitignore)

**No Data for Symbol:**
- Verify the stock symbol is correct
- Some symbols may not be available in the API
- Try common symbols like AAPL, GOOGL, MSFT first

## Dependencies

- streamlit: Web framework
- pandas: Data manipulation
- plotly: Interactive charts
- requests: API calls
- python-dotenv: Environment variable loading
- numpy: Numerical operations