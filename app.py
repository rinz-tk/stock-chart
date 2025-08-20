import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv

# Load environment variables from .env file if it exists
load_dotenv()

# Configure the page
st.set_page_config(
    page_title="Stock Price Viewer",
    page_icon="📈",
    layout="wide"
)

def fetch_stock_data(symbol, api_key):
    """
    Fetch 7-day historical stock data from Twelve Data API
    """
    # Calculate date range for last 10 calendar days to ensure we get 7 trading days
    end_date = datetime.now().strftime('%Y-%m-%d')
    start_date = (datetime.now() - timedelta(days=10)).strftime('%Y-%m-%d')
    
    # Twelve Data API endpoint for time series data
    url = "https://api.twelvedata.com/time_series"
    
    params = {
        'symbol': symbol.upper(),
        'interval': '1day',
        'start_date': start_date,
        'end_date': end_date,
        'apikey': api_key,
        'format': 'JSON'
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        # Check if API returned an error
        if 'code' in data and data['code'] != 200:
            error_message = data.get('message', 'Unknown error')
            
            # Provide user-friendly error messages for common issues
            if '**symbol**' in error_message.lower() or 'symbol or figi parameter is missing or invalid' in error_message.lower():
                return None, f"'{symbol.upper()}' is not a valid stock symbol. Please check the spelling and try again with a valid symbol like AAPL, GOOGL, or TSLA."
            elif 'api key' in error_message.lower():
                return None, "There's an issue with the API key. Please check your Twelve Data API key configuration."
            elif 'limit' in error_message.lower():
                return None, "API rate limit reached. Please wait a moment before trying again."
            else:
                return None, f"API Error: {error_message}"
        
        if 'values' not in data:
            return None, f"No price data found for '{symbol.upper()}'. This might not be a valid stock symbol or data might not be available. Please try a different symbol."
        
        return data, None
        
    except requests.exceptions.Timeout:
        return None, "Request timed out. Please try again."
    except requests.exceptions.RequestException as e:
        return None, f"Network error: {str(e)}"
    except Exception as e:
        return None, f"Unexpected error: {str(e)}"

def process_stock_data(data):
    """
    Process the API response and convert to DataFrame, filtering for trading days only
    """
    values = data['values']
    
    # Convert to DataFrame
    df = pd.DataFrame(values)
    df['datetime'] = pd.to_datetime(df['datetime'])
    
    # Convert price columns to numeric
    price_columns = ['open', 'high', 'low', 'close']
    for col in price_columns:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    
    # Filter out weekends (Saturday=5, Sunday=6) and keep only trading days
    df = df[df['datetime'].dt.dayofweek < 5]  # Monday=0 through Friday=4
    
    # Sort by date (oldest first)
    df = df.sort_values('datetime').reset_index(drop=True)
    
    # Limit to most recent 7 trading days if we have more
    if len(df) > 7:
        df = df.tail(7).reset_index(drop=True)
    
    return df

def create_price_chart(df, symbol):
    """
    Create an interactive price chart using Plotly
    """
    fig = go.Figure()
    
    # Add closing price line
    fig.add_trace(go.Scatter(
        x=df['datetime'],
        y=df['close'],
        mode='lines+markers',
        name='Close Price',
        line=dict(color='#1f77b4', width=2),
        marker=dict(size=6),
        hovertemplate='<b>%{x}</b><br>Close: $%{y:.2f}<extra></extra>'
    ))
    
    # Add high-low range as filled area
    fig.add_trace(go.Scatter(
        x=df['datetime'],
        y=df['high'],
        fill=None,
        mode='lines',
        line_color='rgba(0,0,0,0)',
        showlegend=False,
        hoverinfo='skip'
    ))
    
    fig.add_trace(go.Scatter(
        x=df['datetime'],
        y=df['low'],
        fill='tonexty',
        mode='lines',
        line_color='rgba(0,0,0,0)',
        name='High-Low Range',
        fillcolor='rgba(31, 119, 180, 0.2)',
        hovertemplate='<b>%{x}</b><br>High: $' + df['high'].astype(str) + '<br>Low: $%{y:.2f}<extra></extra>'
    ))
    
    # Update layout
    fig.update_layout(
        title=f'{symbol.upper()} - Last 7 Trading Days',
        xaxis_title='Date',
        yaxis_title='Price (USD)',
        hovermode='x unified',
        template='plotly_white',
        height=500,
        margin=dict(l=0, r=0, t=50, b=0)
    )
    
    # Format x-axis to show dates nicely
    fig.update_xaxes(
        tickformat='%b %d',
        tickmode='linear',
        dtick=86400000.0  # 1 day in milliseconds
    )
    
    return fig

def display_stock_info(data, df):
    """
    Display basic stock information
    """
    meta = data.get('meta', {})
    latest_data = df.iloc[-1] if not df.empty else None
    
    if latest_data is not None:
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                label="Current Price",
                value=f"${latest_data['close']:.2f}",
                delta=f"{latest_data['close'] - df.iloc[-2]['close']:.2f}" if len(df) > 1 else None
            )
        
        with col2:
            st.metric(
                label="Daily High",
                value=f"${latest_data['high']:.2f}"
            )
        
        with col3:
            st.metric(
                label="Daily Low",
                value=f"${latest_data['low']:.2f}"
            )
        
        with col4:
            st.metric(
                label="Volume",
                value=f"{int(float(latest_data.get('volume', 0))):,}" if latest_data.get('volume') else "N/A"
            )

def main():
    st.title("📈 Stock Price Viewer")
    st.markdown("Enter a stock symbol to view the last 7 trading days of price data")
    
    # Get API key from environment variables
    api_key = os.getenv("TWELVE_DATA_API_KEY", "demo")
    
    # Input section
    col1, col2 = st.columns([3, 1])
    
    with col1:
        symbol = st.text_input(
            "Stock Symbol",
            placeholder="Enter stock symbol (e.g., AAPL, GOOGL, TSLA)",
            help="Enter a valid stock symbol to fetch price data"
        )
    
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)  # Add spacing
        fetch_button = st.button("Get Data", type="primary")
    
    # Display data when symbol is provided and button is clicked or Enter is pressed
    if symbol and (fetch_button or symbol):
        if len(symbol.strip()) == 0:
            st.error("Please enter a valid stock symbol")
            return
        
        # Show loading spinner
        with st.spinner(f"Fetching data for {symbol.upper()}..."):
            data, error = fetch_stock_data(symbol.strip(), api_key)
        
        if error:
            st.error(error)
            return
        
        if data is None:
            st.error("Failed to fetch data. Please try again.")
            return
        
        # Process the data
        try:
            df = process_stock_data(data)
            
            if df.empty:
                st.warning(f"No data available for symbol '{symbol.upper()}'")
                return
            
            # Display stock information
            st.subheader(f"📊 {symbol.upper()} Stock Information")
            display_stock_info(data, df)
            
            st.markdown("---")
            
            # Display the chart
            st.subheader("📈 Price Chart")
            fig = create_price_chart(df, symbol)
            st.plotly_chart(fig, use_container_width=True)
            
            # Display raw data in an expander
            with st.expander("📋 Raw Data"):
                st.dataframe(
                    df[['datetime', 'open', 'high', 'low', 'close', 'volume']].rename(columns={
                        'datetime': 'Date',
                        'open': 'Open',
                        'high': 'High',
                        'low': 'Low',
                        'close': 'Close',
                        'volume': 'Volume'
                    }),
                    use_container_width=True
                )
            
        except Exception as e:
            st.error(f"Error processing data: {str(e)}")
    
    elif symbol and not fetch_button:
        st.info("Click 'Get Data' to fetch stock information")
    
    # Add footer with API information
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #666; font-size: 0.8em;'>
        Data provided by <a href='https://twelvedata.com/' target='_blank'>Twelve Data</a>
        </div>
        """,
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()
