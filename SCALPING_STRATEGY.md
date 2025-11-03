# 🎯 SCALPING STRATEGY - H1 + M30 + M15 Focus

## 📊 Triết Lý Mới

**Trước (Swing Trading):**
- D1 + H4 là chính → Xu hướng dài hạn
- Ít tín hiệu, nhiều "CHỜ ĐỢI"
- Hold time: Giờ → Ngày

**Sau (Scalping):**
- **H1 + M30 + M15 là chính** → Entry ngắn hạn
- Nhiều tín hiệu hơn, ít "CHỜ ĐỢI"
- Hold time: Phút → Giờ
- D1, H4 chỉ là tham khảo xu hướng lớn

---

## 🏆 Hệ Thống 4 Cấp Độ Confidence

### 1️⃣ RẤT CAO (Perfect Scalping Setup)
**Điều kiện:**
```
H1 = TĂNG/GIẢM
+ M30 = MUA/BÁN  
+ M15 = MUA/BÁN
= Triple Confirmation ✅✅✅
```

**Entry:**
- LONG: `min(support_m30, BB_Lower, support_m15)`
- SHORT: `max(resistance_m30, BB_Upper, resistance_m15)`

**Risk:**
- SL: 3% (thoải mái)
- TP: 5%
- Win Rate Expected: 70-80%

---

### 2️⃣ CAO (Strong Setup)
**Điều kiện:**
```
H1 = TĂNG/GIẢM
+ (M30 = MUA/BÁN OR M15 = MUA/BÁN)
= Double Confirmation ✅✅
```

**Entry:**
- LONG: `min(support_m30, BB_Lower)`
- SHORT: `max(resistance_m30, BB_Upper)`

**Risk:**
- SL: 3%
- TP: 5%
- Win Rate Expected: 60-70%

---

### 3️⃣ TRUNG BÌNH (Moderate Setup)
**Điều kiện:**
```
M30 = MUA/BÁN
+ M15 = MUA/BÁN
(Không cần H1 confirm)
```

**Entry:**
- LONG: `BB_Lower`
- SHORT: `BB_Upper`

**Risk:**
- SL: 2% (chặt hơn)
- TP: 4%
- Win Rate Expected: 50-60%

---

### 4️⃣ THẤP (Weak Setup - Cân nhắc CHỜ ĐỢI)
**Điều kiện:**
```
Chỉ M15 = MUA/BÁN
hoặc chỉ M30 = MUA/BÁN
```

**Entry:**
- LONG: `BB_Lower`
- SHORT: `BB_Upper`

**Risk:**
- SL: 1.5% (rất chặt)
- TP: 3%
- Win Rate Expected: 40-50%
- **Khuyên nghị: CHỜ ĐỢI nếu không có chart pattern mạnh**

---

## 🎲 Priority Logic Flow

```
┌─────────────────────────────────────┐
│  CHECK 1: H1 + M30 + M15 align?    │
│  → YES: Confidence = RẤT CAO ⭐⭐⭐⭐⭐ │
└─────────────────────────────────────┘
              ↓ NO
┌─────────────────────────────────────┐
│  CHECK 2: H1 + (M30 or M15)?       │
│  → YES: Confidence = CAO ⭐⭐⭐⭐      │
└─────────────────────────────────────┘
              ↓ NO
┌─────────────────────────────────────┐
│  CHECK 3: M30 + M15 align?         │
│  → YES: Confidence = TRUNG BÌNH ⭐⭐⭐│
└─────────────────────────────────────┘
              ↓ NO
┌─────────────────────────────────────┐
│  CHECK 4: Only M15 or M30?         │
│  → YES: Confidence = THẤP ⭐⭐        │
└─────────────────────────────────────┘
              ↓ NO
┌─────────────────────────────────────┐
│  NO CLEAR SIGNAL                   │
│  → Confidence = KHÔNG RÕ           │
│  → Recommendation: CHỜ ĐỢI          │
└─────────────────────────────────────┘
```

---

## 📈 Entry Type Decision

### LIMIT vs MARKET

**LONG LIMIT** (giá cao hơn entry zone > 0.5%):
```python
if current_price > optimal_long_entry * 1.005:
    → "LONG LIMIT" at optimal_long_entry
```

**LONG MARKET** (giá đã ở hoặc dưới entry zone):
```python
if current_price <= optimal_long_entry * 1.005:
    → "LONG MARKET" at current_price
```

**SHORT LIMIT** (giá thấp hơn entry zone > 0.5%):
```python
if current_price < optimal_short_entry * 0.995:
    → "SHORT LIMIT" at optimal_short_entry
```

**SHORT MARKET** (giá đã ở hoặc trên entry zone):
```python
if current_price >= optimal_short_entry * 0.995:
    → "SHORT MARKET" at current_price
```

---

## 🛡️ Risk Management Matrix

| Confidence | Stop Loss | Take Profit | R:R Ratio | Max Position |
|-----------|-----------|-------------|-----------|--------------|
| RẤT CAO   | 3%        | 5%          | 1:1.67    | 100%         |
| CAO       | 3%        | 5%          | 1:1.67    | 80%          |
| TRUNG BÌNH| 2%        | 4%          | 1:2       | 50%          |
| THẤP      | 1.5%      | 3%          | 1:2       | 25%          |

---

## 💡 Vai Trò Các Timeframes

### H1 (1 Hour) - **TRỤ CỘT CHÍNH** 🏛️
- Xác định xu hướng ngắn hạn
- EMA50, ADX(14)
- **Nếu H1 đồng ý → Confidence tăng mạnh**

### M30 (30 Minutes) - **TÍN HIỆU ENTRY** 🎯
- RSI(14), MACD, Bollinger Bands, Stochastic RSI
- Multi-indicator confirmation
- **2+ indicators confirm → MUA/BÁN signal**

### M15 (15 Minutes) - **TIMING CHÍNH XÁC** ⏱️
- RSI(14), MACD crossover, ADX, Volume
- Entry timing cuối cùng
- **MACD Golden/Death Cross = +2 điểm**

### H4 (4 Hours) - **Context** 📖
- MACD, ADX
- Chỉ dùng để tham khảo xu hướng trung hạn
- Không quyết định chính

### D1 (Daily) - **Big Picture** 🌍
- EMA200, ADX, Pivot Points
- Biết đang ở đâu trong xu hướng lớn
- Tránh trade ngược trend D1 mạnh

---

## 🎓 Example Scenarios

### Scenario 1: Perfect Scalping Setup ⭐⭐⭐⭐⭐
```
H1: TĂNG (EMA50 > giá, +DI > -DI)
M30: MUA (RSI=28, MACD cross up, giá < BB_Lower, Volume cao)
M15: MUA (RSI=32, MACD Golden Cross, ADX=30)

→ Confidence: RẤT CAO
→ Entry: min(support_m30, BB_Lower, support_m15) = $42,150
→ Current Price: $42,500
→ Decision: LONG LIMIT at $42,150
→ SL: $40,886 (3% below)
→ TP: $44,258 (5% above)
```

### Scenario 2: Good Setup ⭐⭐⭐⭐
```
H1: TĂNG
M30: MUA
M15: TRUNG LẬP (chưa confirm)

→ Confidence: CAO
→ Entry: min(support_m30, BB_Lower) = $42,300
→ Current Price: $42,200
→ Decision: LONG MARKET at $42,200
→ SL: $40,934 (3%)
→ TP: $44,310 (5%)
```

### Scenario 3: Moderate Setup ⭐⭐⭐
```
H1: GIẢM (conflict!)
M30: MUA
M15: MUA

→ Confidence: TRUNG BÌNH (H1 không hỗ trợ)
→ Entry: BB_Lower = $42,400
→ Current Price: $42,600
→ Decision: LONG LIMIT at $42,400
→ SL: $41,552 (2% - chặt hơn)
→ TP: $44,096 (4%)
```

### Scenario 4: Weak Setup ⭐⭐
```
H1: TRUNG LẬP
M30: TRUNG LẬP
M15: MUA (chỉ mỗi M15)

→ Confidence: THẤP
→ Entry: BB_Lower = $42,500
→ Current Price: $42,450
→ Decision: Consider CHỜ ĐỢI unless strong chart pattern
→ If enter: SL: $41,812 (1.5%), TP: $43,775 (3%)
```

---

## ⚠️ Important Notes

1. **Volume Confirmation**: Luôn ưu tiên setup có volume cao (>150% average)

2. **MACD Crossover**: Golden Cross/Death Cross = +2 điểm trong scoring system

3. **Dynamic RSI Thresholds**: 
   - High volatility (ATR > 3%): RSI 25/75
   - Normal volatility: RSI 30/70

4. **Swing High/Low**: Dùng swing points (không phải min/max đơn giản)

5. **D1, H4 Filter**: 
   - Nếu D1 và H4 cùng mạnh ngược chiều → Tăng risk, giảm position size
   - Nếu D1, H4 hỗ trợ → Bonus confidence

---

## 🚀 Expected Performance

**Scalping Mode:**
- Tín hiệu/ngày: 5-15 (thay vì 1-3)
- Hold time: 15 phút - 4 giờ
- Win rate target: 60-70%
- R:R ratio: 1:1.5 - 1:2
- Phù hợp: Trader active, theo dõi thường xuyên

**Best Markets:**
- BTC, ETH (liquidity cao)
- Major altcoins trong trending phases
- Tránh low-liquidity coins

**Best Time:**
- High volatility hours
- Asian/European/US sessions overlap
- News/Events days

---

## 📝 Checklist Trước Mỗi Trade

- [ ] H1 trend đã xác định?
- [ ] M30 signal clear (2+ indicators)?
- [ ] M15 confirm hoặc không conflict mạnh?
- [ ] Volume có cao không?
- [ ] Có MACD crossover không?
- [ ] Entry zone hợp lý (BB, Support/Resistance)?
- [ ] SL/TP đã tính theo confidence level?
- [ ] Position size phù hợp với confidence?

---

**Last Updated:** November 2025  
**Strategy Type:** Intraday Scalping  
**Timeframe Focus:** H1, M30, M15  
**Risk Level:** Medium-High  
