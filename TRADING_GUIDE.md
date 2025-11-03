# 🎯 Quick Reference - Advanced Indicators Trading Guide

## ADX(14) - Average Directional Index

**What it measures:** Trend STRENGTH (not direction)

**Interpretation:**
- **ADX > 30**: Very strong trend (excellent for trend-following)
- **ADX 25-30**: Strong trend
- **ADX 20-25**: Medium trend
- **ADX < 20**: Weak trend (choppy market, avoid trading)

**Trading Use:**
- ✅ Trade when ADX > 25 (strong trend)
- ❌ Avoid when ADX < 20 (no trend)
- Best for breakout trades

---

## Bollinger Bands - Volatility & Price Action

**What it measures:** Price volatility and overbought/oversold conditions

**Components:**
- **Upper Band**: SMA(20) + 2×StdDev
- **Middle Band**: SMA(20) 
- **Lower Band**: SMA(20) - 2×StdDev

**Signals:**
- Price touches **Upper Band**: Overbought (potential sell)
- Price touches **Lower Band**: Oversold (potential buy)
- Band width expands: Volatility increasing
- Band width contracts: Volatility decreasing

**Trading Use:**
- Mean reversion trades (buy at lower, sell at upper)
- Trend trades (follow price along upper band)
- Stop Loss placement outside bands

---

## Stochastic RSI - Momentum Oscillator

**What it measures:** RSI sensitivity (faster signals than regular RSI)

**Components:**
- **K Line**: Current Stochastic value (0-100)
- **D Line**: 3-period moving average of K

**Signals:**
- K > 80: Overbought
- K < 20: Oversold
- K crosses above D: Bullish signal
- K crosses below D: Bearish signal
- K > D: Momentum favors buyers
- K < D: Momentum favors sellers

**Trading Use:**
- Short-term entry/exit timing
- Momentum confirmation
- Best in ranging markets (not strong trends)

---

## Pivot Points - Support & Resistance

**What it measures:** Key price levels for daily support/resistance

**Formula:**
```
Pivot = (High + Low + Close) / 3
R1 = 2 × Pivot - Low      (Resistance 1)
R2 = Pivot + (High - Low) (Resistance 2)
S1 = 2 × Pivot - High     (Support 1)
S2 = Pivot - (High - Low) (Support 2)
```

**Levels Priority (from strongest to weakest):**
1. **R2/S2**: Double Pivot (strong resistance/support)
2. **R1/S1**: Main Pivot levels
3. **Pivot**: Balance point

**Trading Use:**
- Take Profit targets (R1, R2)
- Stop Loss placement (S1, S2)
- Entry signals at pivot levels
- Price mean reversion targets

---

## 📊 Combined Trading Strategy

### 1. CONFIRM TREND (D1 + H4 + H1)
```
✅ BUY Setup:
  - D1: Price > EMA200, ADX > 20
  - H4: MACD positive, ADX > 20
  - H1: Price > EMA50, ADX > 20
→ High probability uptrend

❌ SELL Setup:
  - D1: Price < EMA200, ADX > 20
  - H4: MACD negative, ADX > 20
  - H1: Price < EMA50, ADX > 20
→ High probability downtrend
```

### 2. TIME ENTRY (M30 + M15)
```
FOR BUY:
  - M30: RSI < 30 (oversold) OR Price touches Bollinger Lower Band
  - M15: ADX > 25 (strong entry momentum)
  - Stochastic RSI: K < 20 AND K > D (turning up)
→ PLACE BUY ORDER

FOR SELL:
  - M30: RSI > 70 (overbought) OR Price touches Bollinger Upper Band
  - M15: ADX > 25 (strong exit momentum)
  - Stochastic RSI: K > 80 AND K < D (turning down)
→ PLACE SELL ORDER
```

### 3. SET STOP LOSS & TAKE PROFIT
```
Entry Price: Current Price
Stop Loss: Nearest Pivot Support (S1 or S2)
Take Profit 1: First Pivot Resistance (R1)
Take Profit 2: Second Pivot Resistance (R2)

Risk/Reward minimum: 1:2 (SL is 50% of TP distance)
```

---

## 🚨 Risk Management Rules

1. **Never trade against strong ADX trend** (ADX < 20)
2. **Bollinger Bands touching = mean reversion trade** (risky, use small size)
3. **Stochastic RSI extremes are NOT alone enough** (confirm with other indicators)
4. **Pivot Points are LEVELS not signals** (use with trend indicators)
5. **Always use stop loss** (at or below S1/S2)
6. **Risk no more than 2% per trade** (position sizing)

---

## 📱 Using the Bot

1. Open http://localhost:3001 in browser
2. Enter symbol (e.g., BTCUSDT)
3. Click "Phân Tích Ngay!"
4. Read results in this order:
   - 🎯 **Final Signal**: MUA/BÁN/CHỜ ĐỢI
   - 💰 **Order Recommendation**: Entry, SL, TP
   - 🧮 **Logic Bot**: Confirm with ADX trend strength
   - 📈 **Advanced Indicators**: 
     - ADX: Is trend strong enough?
     - Bollinger Bands: Is price at edge?
     - Stochastic RSI: Is momentum building?
   - 👁️ **Vision Bot**: Chart pattern analysis
5. Make trading decision manually (bot is advisory only!)

---

## 💭 Example Trade Analysis

**Signal**: MUA (Buy)
**Entry**: $110,323.71
**Stop Loss**: $108,117.24 (2% risk)
**Take Profit**: $115,839.90 (5% reward)

**Check Advanced Indicators:**
- ✅ D1_ADX: 20.58 (MiddlingTrend) + Price > EMA200
- ✅ H4_ADX: 19.60 (Weak but acceptable)
- ✅ H1_ADX: 20.97 (Consolidating)
- ✅ M15_ADX: 26.61 (STRONG entry confirmation!)
- ✅ M30 Bollinger Bands: Price within bands (normal volatility)
- ✅ M30 Stochastic RSI: K=5.68 (oversold, turning up)

**Decision**: ✅ GOOD TO BUY (multiple confirmations)

---

## ⚠️ Warning Signs - SKIP TRADE

1. ❌ All ADX < 20 (no trend, avoid)
2. ❌ ADX flat/declining (trend losing strength)
3. ❌ Consensus = NO (logic & vision disagree)
4. ❌ Signal = CHỜ ĐỢI (bot unsure)
5. ❌ Entry Price near Pivot Points (could be trapped at level)

---

## 🔄 Update Frequency

- Indicators update when you click "Phân Tích Ngay!"
- Uses latest 5-minute data
- Calculations take ~20-30 seconds (Vision Bot is slower)
- No auto-refresh (click manually to update)

---

## 📞 Support

- Backend logs: Terminal running `python main.py`
- Frontend logs: Browser Developer Console (F12)
- Error? Check that:
  - Backend on http://localhost:8000
  - Frontend on http://localhost:3001
  - Both services running
  - Internet connection (fetches from Binance)

---

**Happy Trading! 📈**
*Remember: Past performance ≠ Future results. Always do your own research!*
