# Overview

This is a stock price visualization application built with Streamlit that allows users to view and analyze stock market data. The application fetches 7 trading days of historical stock data from the Twelve Data API and presents it in an interactive web interface. Users can input stock symbols and view price trends through a clean, user-friendly dashboard.

## Recent Changes (August 2, 2025)
- ✓ Complete stock price viewer app with Streamlit interface
- ✓ Twelve Data API integration with personal API key support
- ✓ User-friendly error messages for invalid stock symbols
- ✓ Proper trading days filtering - excludes weekends and shows exactly 7 trading days
- ✓ Interactive charts with price metrics and data tables
- ✓ Successfully tested with AAPL and GOOGL symbols

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Frontend Architecture
- **Framework**: Streamlit - chosen for rapid prototyping and simple deployment of data applications
- **UI Components**: Native Streamlit widgets for user input and data display
- **Visualization**: Plotly for interactive charts and graphs
- **Layout**: Wide layout configuration for better data visualization space

## Backend Architecture
- **Runtime**: Python-based single-file application
- **Data Processing**: Pandas for data manipulation and analysis
- **API Integration**: Direct HTTP requests using the requests library
- **Error Handling**: Comprehensive error handling for API failures, timeouts, and invalid symbols

## Data Flow
- User inputs stock symbol through Streamlit interface
- Application validates input and makes API request to Twelve Data
- Raw JSON data is processed and transformed using Pandas
- Processed data is visualized using Plotly charts
- Results are displayed in the Streamlit web interface

## Configuration Management
- Environment-based API key management
- Configurable date ranges (currently set to 7-day historical data)
- Timeout handling for API requests (10-second timeout)

# External Dependencies

## Third-Party APIs
- **Twelve Data API**: Primary data source for stock market information
  - Provides daily interval stock data
  - Requires API key authentication
  - Returns JSON formatted time series data
  - Rate limiting and error handling implemented

## Python Libraries
- **Streamlit**: Web application framework for data science applications
- **Requests**: HTTP library for API communication
- **Pandas**: Data manipulation and analysis library
- **Plotly**: Interactive visualization library for charts and graphs
- **DateTime**: Built-in Python library for date/time operations

## Infrastructure
- **Deployment**: Designed for Replit or similar cloud platforms
- **Environment Variables**: API key stored as environment variable for security
- **No Database**: Application operates without persistent storage, fetching fresh data on each request