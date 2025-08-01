#!/usr/bin/env python3
"""
Test script for Bitcoin Price Notifier

This script tests the core functionality without the long intervals.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from bitcoin_price_notifier import BitcoinPriceNotifier
import time

def test_price_fetching():
    """Test the price fetching functionality."""
    print("🧪 Testing Bitcoin price fetching...")
    
    notifier = BitcoinPriceNotifier()
    price = notifier.fetch_bitcoin_price()
    
    if price is not None:
        print(f"✅ Successfully fetched Bitcoin price: ${price:,.2f}")
        return True
    else:
        print("❌ Failed to fetch Bitcoin price")
        return False

def test_price_calculation():
    """Test the price change calculation."""
    print("\n🧪 Testing price change calculation...")
    
    notifier = BitcoinPriceNotifier()
    
    # Test cases
    test_cases = [
        (110, 100, 10.0),    # 10% increase
        (90, 100, -10.0),    # 10% decrease
        (101, 100, 1.0),     # 1% increase
        (99, 100, -1.0),     # 1% decrease
        (100, 100, 0.0),     # No change
    ]
    
    for current, previous, expected in test_cases:
        result = notifier.calculate_price_change(current, previous)
        if abs(result - expected) < 0.01:  # Allow small floating point differences
            print(f"✅ {previous} → {current}: {result:.1f}% (expected {expected:.1f}%)")
        else:
            print(f"❌ {previous} → {current}: {result:.1f}% (expected {expected:.1f}%)")
            return False
    
    return True

def test_notification():
    """Test the notification functionality."""
    print("\n🧪 Testing notification functionality...")
    
    notifier = BitcoinPriceNotifier()
    
    try:
        notifier.show_notification(50000, 49500, 1.01)
        print("✅ Notification test completed (check if you received a notification)")
        return True
    except Exception as e:
        print(f"❌ Notification test failed: {e}")
        return False

def main():
    """Run all tests."""
    print("🚀 Bitcoin Price Notifier - Test Suite")
    print("=" * 50)
    
    tests = [
        ("Price Fetching", test_price_fetching),
        ("Price Calculation", test_price_calculation),
        ("Notification", test_notification),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
        except Exception as e:
            print(f"❌ {test_name} test failed with exception: {e}")
    
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The notifier should work correctly.")
    else:
        print("⚠️  Some tests failed. Please check the issues above.")
    
    return passed == total

if __name__ == "__main__":
    main() 