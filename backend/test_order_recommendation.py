#!/usr/bin/env python3
from services.synthesizer import get_final_conclusion
import json
import asyncio
from services.synthesizer import get_current_price

async def test():
    logic = {
        "signal_M15": "MUA",
        "reason": "EMA và MACD uptrend",
        "trend_D1": "UPTREND",
        "trend_H4": "UPTREND"
    }
    vision = "Chart shows strong uptrend with bullish patterns. Support at key level. Momentum is positive."
    
    # Lấy giá thực
    price = await get_current_price('BTCUSDT')
    print(f"Current BTC Price: ${price}")
    
    print("\nTesting synthesizer with price...")
    result = get_final_conclusion(logic, vision, price)
    print("\nResult:")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    
    print("\n✅ Order Recommendation:")
    print(f"  Signal: {result['final_signal']}")
    print(f"  Entry: ${result['entry_price']:.2f}")
    print(f"  Stop Loss: ${result['stop_loss']:.2f}")
    print(f"  Take Profit: ${result['take_profit']:.2f}")
    if result['final_signal'] == "MUA":
        sl_pct = ((result['entry_price'] - result['stop_loss']) / result['entry_price']) * 100
        tp_pct = ((result['take_profit'] - result['entry_price']) / result['entry_price']) * 100
        print(f"  Risk: {sl_pct:.2f}% | Reward: {tp_pct:.2f}% | R:R = 1:{tp_pct/sl_pct:.2f}")

asyncio.run(test())
