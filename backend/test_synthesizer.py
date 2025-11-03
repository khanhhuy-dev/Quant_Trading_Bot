#!/usr/bin/env python3
from services.synthesizer import get_final_conclusion
import json

logic = {
    "signal_M15": "MUA",
    "reason": "EMA và MACD uptrend",
    "trend_D1": "UPTREND",
    "trend_H4": "UPTREND"
}
vision = "Chart shows strong uptrend with bullish patterns. Support at key level. Momentum is positive."

print("Testing synthesizer...")
print("Logic input:", json.dumps(logic, indent=2, ensure_ascii=False))
print("Vision input:", vision)
print("\nCalling get_final_conclusion...")

result = get_final_conclusion(logic, vision)
print("\nResult:")
print(json.dumps(result, indent=2, ensure_ascii=False))
