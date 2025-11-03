#!/usr/bin/env python
import asyncio
import httpx
import json

async def test_full_pipeline():
    """Test the full pipeline with new advanced indicators"""
    try:
        print("🚀 Testing full crypto analysis pipeline with advanced indicators...")
        print("=" * 70)
        
        async with httpx.AsyncClient() as client:
            # Test endpoint
            url = "http://localhost:8000/analyze"
            payload = {
                "symbol": "BTCUSDT"
            }
            
            print("\n📡 Sending request to FastAPI backend...")
            print(f"URL: {url}")
            print(f"Symbol: {payload['symbol']}")
            
            response = await client.post(url, json=payload, timeout=60.0)
            
            if response.status_code == 200:
                print("\n✅ Response received (200 OK)")
                result = response.json()
                
                # Display Key Results
                print("\n" + "=" * 70)
                print("📊 ANALYSIS RESULTS:")
                print("=" * 70)
                
                print(f"\n🎯 Final Signal: {result.get('final_signal', 'N/A')}")
                print(f"📝 Conclusion: {result.get('conclusion', 'N/A')[:200]}...")
                print(f"🤝 Consensus: {'✅ YES' if result.get('consensus') else '❌ NO'}")
                
                # Order Recommendation
                if result.get('entry_price'):
                    print("\n💰 Trading Recommendation:")
                    print(f"   Entry: ${result.get('entry_price', 0):.2f}")
                    print(f"   Stop Loss: ${result.get('stop_loss', 0):.2f}")
                    print(f"   Take Profit: ${result.get('take_profit', 0):.2f}")
                
                # Logic Analysis with Advanced Indicators
                print("\n🧮 Logic Bot Analysis:")
                logic = result.get('logic_analysis', {})
                print(f"   D1 Trend: {logic.get('trend_D1')} - {logic.get('trend_D1_detail')}")
                print(f"   H4 Trend: {logic.get('trend_H4')} - {logic.get('trend_H4_detail')}")
                print(f"   H1 Trend: {logic.get('trend_H1')} - {logic.get('trend_H1_detail')}")
                print(f"   M30 Signal: {logic.get('signal_M30')} - {logic.get('signal_M30_detail')}")
                print(f"   M15 Signal: {logic.get('signal_M15')} - {logic.get('reason')}")
                
                # Advanced Indicators
                print("\n📈 Advanced Indicators:")
                indicators = logic.get('indicators', {})
                
                adx_indicators = {k: v for k, v in indicators.items() if 'ADX' in k}
                if adx_indicators:
                    print("   ADX (Trend Strength):")
                    for key, value in adx_indicators.items():
                        if value:
                            strength = "💪 STRONG" if value > 25 else "💤 WEAK" if value < 20 else "➡️ NEUTRAL"
                            print(f"      {key}: {value:.2f} {strength}")
                
                bb_indicators = {k: v for k, v in indicators.items() if 'BB' in k}
                if bb_indicators:
                    print("   Bollinger Bands (M30):")
                    print(f"      Upper: {indicators.get('M30_BB_Upper'):.4f}")
                    print(f"      Middle: {indicators.get('M30_BB_Middle'):.4f}")
                    print(f"      Lower: {indicators.get('M30_BB_Lower'):.4f}")
                
                stoch_indicators = {k: v for k, v in indicators.items() if 'Stoch' in k}
                if stoch_indicators:
                    print("   Stochastic RSI (M30):")
                    print(f"      K: {indicators.get('M30_StochK'):.2f}")
                    print(f"      D: {indicators.get('M30_StochD'):.2f}")
                
                pivot_indicators = {k: v for k, v in indicators.items() if 'Pivot' in k or 'R' in k or 'S' in k}
                if pivot_indicators:
                    print("   Pivot Points (Daily):")
                    print(f"      R2: {indicators.get('D1_R2'):.4f}")
                    print(f"      R1: {indicators.get('D1_R1'):.4f}")
                    print(f"      Pivot: {indicators.get('D1_Pivot'):.4f}")
                    print(f"      S1: {indicators.get('D1_S1'):.4f}")
                    print(f"      S2: {indicators.get('D1_S2'):.4f}")
                
                # Vision Analysis (first 200 chars)
                print("\n👁️ Vision Bot Analysis:")
                print(f"   {result.get('vision_analysis', 'N/A')[:200]}...")
                
                print("\n" + "=" * 70)
                print("✅ Full pipeline test PASSED!")
                print("=" * 70)
                
            else:
                print(f"\n❌ Error: {response.status_code}")
                print(response.text)
                
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_full_pipeline())
