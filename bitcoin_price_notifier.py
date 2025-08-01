#!/usr/bin/env python3
"""
Bitcoin Price Notifier

A Python script that fetches Bitcoin price every 10 minutes and shows
desktop notifications if the price changes more than 1%.
"""

import requests
import time
import json
import logging
import subprocess
import platform
from datetime import datetime
from typing import Optional, Dict, Any

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('bitcoin_notifier.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class BitcoinPriceNotifier:
    def __init__(self, threshold_percent: float = 1.0, interval_minutes: int = 10):
        """
        Initialize the Bitcoin price notifier.
        
        Args:
            threshold_percent: Percentage change threshold for notifications (default: 1.0%)
            interval_minutes: Interval between price checks in minutes (default: 10)
        """
        self.threshold_percent = threshold_percent
        self.interval_seconds = interval_minutes * 60
        self.last_price: Optional[float] = None
        self.api_url = "https://api.coingecko.com/api/v3/simple/price"
        self.params = {
            "ids": "bitcoin",
            "vs_currencies": "usd"
        }
        
    def fetch_bitcoin_price(self) -> Optional[float]:
        """
        Fetch current Bitcoin price from CoinGecko API.
        
        Returns:
            Current Bitcoin price in USD or None if failed
        """
        try:
            response = requests.get(self.api_url, params=self.params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            price = data.get("bitcoin", {}).get("usd")
            
            if price is not None:
                logger.info(f"Current Bitcoin price: ${price:,.2f}")
                return float(price)
            else:
                logger.error("Price data not found in API response")
                return None
                
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to fetch Bitcoin price: {e}")
            return None
        except (KeyError, ValueError, TypeError) as e:
            logger.error(f"Error parsing price data: {e}")
            return None
    
    def calculate_price_change(self, current_price: float, previous_price: float) -> float:
        """
        Calculate the percentage change in price.
        
        Args:
            current_price: Current Bitcoin price
            previous_price: Previous Bitcoin price
            
        Returns:
            Percentage change (positive for increase, negative for decrease)
        """
        if previous_price == 0:
            return 0.0
        return ((current_price - previous_price) / previous_price) * 100
    
    def show_notification(self, current_price: float, previous_price: float, change_percent: float):
        """
        Show desktop notification for significant price changes.
        
        Args:
            current_price: Current Bitcoin price
            previous_price: Previous Bitcoin price
            change_percent: Percentage change
        """
        direction = "increased" if change_percent > 0 else "decreased"
        change_abs = abs(change_percent)
        
        title = f"Bitcoin Price Alert"
        message = (
            f"Bitcoin price has {direction} by {change_abs:.2f}%\n"
            f"Previous: ${previous_price:,.2f}\n"
            f"Current: ${current_price:,.2f}"
        )
        
        try:
            system = platform.system()
            
            if system == "Darwin":  # macOS
                # Use osascript for macOS notifications
                script = f'''
                display notification "{message}" with title "{title}"
                '''
                subprocess.run(['osascript', '-e', script], check=True)
                
            elif system == "Linux":
                # Use notify-send for Linux
                subprocess.run([
                    'notify-send', 
                    title, 
                    message,
                    '--icon=bitcoin',
                    '--urgency=normal'
                ], check=True)
                
            elif system == "Windows":
                # Use PowerShell for Windows notifications
                ps_script = f'''
                [Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] | Out-Null
                [Windows.UI.Notifications.ToastNotification, Windows.UI.Notifications, ContentType = WindowsRuntime] | Out-Null
                [Windows.Data.Xml.Dom.XmlDocument, Windows.Data.Xml.Dom.XmlDocument, ContentType = WindowsRuntime] | Out-Null
                
                $template = @"
                <toast>
                    <visual>
                        <binding template="ToastGeneric">
                            <text>{title}</text>
                            <text>{message}</text>
                        </binding>
                    </visual>
                </toast>
"@
                
                $xml = New-Object Windows.Data.Xml.Dom.XmlDocument
                $xml.LoadXml($template)
                $toast = New-Object Windows.UI.Notifications.ToastNotification $xml
                [Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier("Bitcoin Price Notifier").Show($toast)
                '''
                subprocess.run(['powershell', '-Command', ps_script], check=True)
            else:
                logger.warning(f"Unsupported operating system: {system}")
                return
                
            logger.info(f"Notification sent: {title} - {message}")
            
        except subprocess.CalledProcessError as e:
            logger.error(f"Failed to show notification: {e}")
        except Exception as e:
            logger.error(f"Failed to show notification: {e}")
    
    def run(self):
        """
        Main loop to continuously monitor Bitcoin price.
        """
        logger.info(f"Starting Bitcoin Price Notifier")
        logger.info(f"Threshold: {self.threshold_percent}% change")
        logger.info(f"Check interval: {self.interval_seconds // 60} minutes")
        
        try:
            while True:
                current_price = self.fetch_bitcoin_price()
                
                if current_price is not None:
                    if self.last_price is not None:
                        change_percent = self.calculate_price_change(current_price, self.last_price)
                        
                        if abs(change_percent) >= self.threshold_percent:
                            self.show_notification(current_price, self.last_price, change_percent)
                        else:
                            logger.info(f"Price change ({change_percent:.2f}%) below threshold ({self.threshold_percent}%)")
                    else:
                        logger.info("First price fetch - no comparison available")
                    
                    self.last_price = current_price
                else:
                    logger.warning("Failed to fetch price, will retry on next interval")
                
                logger.info(f"Next check in {self.interval_seconds // 60} minutes...")
                time.sleep(self.interval_seconds)
                
        except KeyboardInterrupt:
            logger.info("Bitcoin Price Notifier stopped by user")
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            raise

def main():
    """Main function to run the Bitcoin price notifier."""
    print("🚀 Bitcoin Price Notifier")
    print("=" * 40)
    
    # You can customize these parameters
    threshold = 1.0  # 1% change threshold
    interval = 10    # 10 minutes interval
    
    notifier = BitcoinPriceNotifier(
        threshold_percent=threshold,
        interval_minutes=interval
    )
    
    notifier.run()

if __name__ == "__main__":
    main() 