#!/usr/bin/env python
"""
FINAL VERIFICATION TEST - Advanced Indicators Integration
This script verifies that all advanced indicators are working correctly
"""

import asyncio
import httpx
import sys
from datetime import datetime

async def verify_system():
    """Run final verification of the complete system"""
    
    print("\n" + "="*80)
    print("🔍 FINAL VERIFICATION - Advanced Indicators Integration".center(80))
    print("="*80 + "\n")
    
    checks = []
    
    # Check 1: Backend connectivity
    print("✓ Check 1: Backend connectivity...")
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get("http://localhost:8000/docs", timeout=5.0)
            if response.status_code == 200:
                print("  ✅ Backend is running on http://localhost:8000")
                checks.append(("Backend", True))
            else:
                print("  ❌ Backend returned non-200 status")
                checks.append(("Backend", False))
    except Exception as e:
        print(f"  ❌ Cannot connect to backend: {e}")
        checks.append(("Backend", False))
    
    # Check 2: API analysis endpoint
    print("\n✓ Check 2: API analysis endpoint...")
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                "http://localhost:8000/analyze",
                json={"symbol": "BTCUSDT"},
                timeout=60.0
            )
            if response.status_code == 200:
                result = response.json()
                print("  ✅ API endpoint working")
                checks.append(("API Endpoint", True))
                
                # Check 3: Response structure
                print("\n✓ Check 3: Response structure...")
                required_fields = ["final_signal", "entry_price", "stop_loss", "take_profit", "logic_analysis"]
                all_present = all(field in result for field in required_fields)
                if all_present:
                    print(f"  ✅ All required fields present: {', '.join(required_fields)}")
                    checks.append(("Response Structure", True))
                else:
                    print("  ❌ Missing required fields")
                    checks.append(("Response Structure", False))
                
                # Check 4: Advanced indicators
                print("\n✓ Check 4: Advanced indicators...")
                indicators = result.get("logic_analysis", {}).get("indicators", {})
                adv_indicators = {
                    "D1_ADX": "ADX D1",
                    "H4_ADX": "ADX H4", 
                    "H1_ADX": "ADX H1",
                    "M15_ADX": "ADX M15",
                    "M30_BB_Upper": "Bollinger Bands",
                    "M30_StochK": "Stochastic RSI",
                    "D1_Pivot": "Pivot Points"
                }
                
                adv_found = {}
                for key, name in adv_indicators.items():
                    if key in indicators and indicators[key] is not None:
                        value = indicators[key]
                        if isinstance(value, float):
                            adv_found[name] = value
                            print(f"  ✅ {name}: {value:.2f}")
                        else:
                            adv_found[name] = value
                            print(f"  ✅ {name}: {value}")
                    else:
                        print(f"  ❌ {name}: Missing or None")
                
                if len(adv_found) >= 5:  # At least 5 of 7 advanced indicators
                    print(f"\n  ✅ Advanced indicators working: {len(adv_found)}/7 found")
                    checks.append(("Advanced Indicators", True))
                else:
                    print(f"\n  ❌ Advanced indicators: Only {len(adv_found)}/7 found")
                    checks.append(("Advanced Indicators", False))
                
            else:
                print(f"  ❌ API returned {response.status_code}: {response.text[:100]}")
                checks.append(("API Endpoint", False))
                checks.append(("Response Structure", False))
                checks.append(("Advanced Indicators", False))
                
    except Exception as e:
        print(f"  ❌ Error calling API: {e}")
        checks.append(("API Endpoint", False))
        checks.append(("Response Structure", False))
        checks.append(("Advanced Indicators", False))
    
    # Summary
    print("\n" + "="*80)
    print("📊 VERIFICATION SUMMARY".center(80))
    print("="*80)
    
    passed = sum(1 for _, result in checks if result)
    total = len(checks)
    
    for check_name, result in checks:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{check_name:.<50} {status}")
    
    print("\n" + "-"*80)
    print(f"Total: {passed}/{total} checks passed".center(80))
    
    if passed == total:
        print("\n🎉 ALL CHECKS PASSED! System is ready to use!".center(80))
        print("="*80 + "\n")
        return True
    else:
        print(f"\n⚠️  {total - passed} checks failed. Please verify setup.".center(80))
        print("="*80 + "\n")
        return False

if __name__ == "__main__":
    result = asyncio.run(verify_system())
    sys.exit(0 if result else 1)
