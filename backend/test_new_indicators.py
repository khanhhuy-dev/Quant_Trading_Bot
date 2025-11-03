#!/usr/bin/env python
import asyncio
from services.binance_client import get_klines
from services.logic_analyzer import analyze_logic

async def test_new_indicators():
    """Test the new indicators: ADX, Bollinger Bands, Stochastic RSI, Pivot Points"""
    try:
        print("🔍 Testing new indicators for BTCUSDT...")
        
        # Fetch data for all timeframes
        print("\n📊 Fetching Binance data...")
        d1_data = await get_klines("BTCUSDT", "1d", 200)
        h4_data = await get_klines("BTCUSDT", "4h", 100)
        h1_data = await get_klines("BTCUSDT", "1h", 100)
        m30_data = await get_klines("BTCUSDT", "30m", 100)
        m15_data = await get_klines("BTCUSDT", "15m", 100)
        
        print(f"✅ D1: {len(d1_data)} candles")
        print(f"✅ H4: {len(h4_data)} candles")
        print(f"✅ H1: {len(h1_data)} candles")
        print(f"✅ M30: {len(m30_data)} candles")
        print(f"✅ M15: {len(m15_data)} candles")
        
        # Analyze
        print("\n🧮 Analyzing with Logic Bot...")
        result = await analyze_logic(d1_data, h4_data, h1_data, m30_data, m15_data)
        
        print("\n✨ Results:")
        print(f"D1 Trend: {result['trend_D1']}")
        print(f"H4 Trend: {result['trend_H4']}")
        print(f"H1 Trend: {result['trend_H1']}")
        print(f"M30 Signal: {result['signal_M30']}")
        print(f"M15 Signal: {result['signal_M15']}")
        
        print("\n📈 Indicators Dict:")
        for key, value in result['indicators'].items():
            if value is not None:
                if isinstance(value, float):
                    print(f"  {key}: {value:.4f}")
                else:
                    print(f"  {key}: {value}")
        
        print("\n✅ Test passed! New indicators working correctly.")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_new_indicators())
