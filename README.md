# Bitcoin Price Notifier

A Python script that monitors Bitcoin price every 10 minutes and shows desktop notifications when the price changes more than 1%.

## Features

- 🔄 Fetches Bitcoin price every 10 minutes using the CoinGecko API
- 📊 Tracks price changes and calculates percentage differences
- 🔔 Shows desktop notifications when price changes exceed 1%
- 📝 Comprehensive logging to both console and file
- ⚙️ Configurable threshold and interval settings
- 🛡️ Error handling and graceful failure recovery

## Requirements

- Python 3.7 or higher
- Internet connection for API calls
- Desktop environment that supports notifications:
  - **macOS**: Built-in notification system (no additional setup required)
  - **Linux**: `notify-send` command (usually pre-installed)
  - **Windows**: Windows 10/11 with notification permissions enabled

## Installation

1. Clone or download this repository:
```bash
git clone <repository-url>
cd crypto-price-notifier
```

2. Create and activate a virtual environment (recommended):
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

Run the script with default settings (1% threshold, 10-minute intervals):

```bash
# Make sure your virtual environment is activated
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Run the notifier
python bitcoin_price_notifier.py
```

### Testing

Before running the main script, you can test the functionality:

```bash
# Run the comprehensive test suite
python test_notifier.py

# Or run a quick test
python quick_test.py
```

### Customizing Settings

You can modify the threshold and interval by editing the `main()` function in `bitcoin_price_notifier.py`:

```python
def main():
    # Customize these parameters
    threshold = 1.0  # 1% change threshold
    interval = 10    # 10 minutes interval
    
    notifier = BitcoinPriceNotifier(
        threshold_percent=threshold,
        interval_minutes=interval
    )
    
    notifier.run()
```

### Running in Background

To run the script in the background:

**On macOS/Linux:**
```bash
# Make sure virtual environment is activated
source venv/bin/activate
nohup python bitcoin_price_notifier.py > output.log 2>&1 &
```

**On Windows:**
```bash
# Make sure virtual environment is activated
venv\Scripts\activate
python bitcoin_price_notifier.py > output.log 2>&1
```

## How It Works

1. **Price Fetching**: The script uses the CoinGecko API to fetch current Bitcoin prices
2. **Change Calculation**: Compares the current price with the previous price to calculate percentage change
3. **Notification Trigger**: If the change exceeds the threshold (default 1%), a desktop notification is shown
4. **Logging**: All activities are logged to both console and `bitcoin_notifier.log` file
5. **Continuous Monitoring**: The process repeats every 10 minutes (configurable)

## Logging

The script creates a log file `bitcoin_notifier.log` with detailed information about:
- Price fetches and current prices
- Price changes and percentage calculations
- Notification events
- Errors and warnings

## API Information

This script uses the [CoinGecko API](https://www.coingecko.com/en/api), which is free and doesn't require an API key for basic usage.

## Troubleshooting

### Notification Issues

- **macOS**: Make sure notifications are enabled in System Preferences > Notifications
- **Linux**: Ensure you have a notification daemon running (like `notify-osd` or `dunst`)
- **Windows**: Check Windows notification settings

### API Issues

- If you encounter API rate limiting, the script will retry on the next interval
- Check your internet connection if price fetching fails
- The script includes error handling and will continue running even if individual requests fail

### Permission Issues

Make sure the script has permission to:
- Write to the current directory (for log files)
- Access the internet (for API calls)

## Stopping the Script

To stop the script, press `Ctrl+C` in the terminal where it's running.

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve this project. 