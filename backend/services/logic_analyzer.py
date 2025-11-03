import pandas as pd
import pandas_ta as ta
from typing import Dict


async def analyze_logic(data_d1: pd.DataFrame, data_h4: pd.DataFrame, data_h1: pd.DataFrame, data_m30: pd.DataFrame, data_m15: pd.DataFrame) -> Dict:
    """
    Phân tích kỹ thuật sử dụng các chỉ báo (Luồng A - Logic)
    
    Args:
        data_d1: DataFrame khung D1
        data_h4: DataFrame khung H4
        data_h1: DataFrame khung H1 (mới)
        data_m30: DataFrame khung M30 (mới)
        data_m15: DataFrame khung M15
    
    Returns:
        Dictionary chứa kết quả phân tích logic
    """
    
    # Tính toán chỉ báo cho D1
    data_d1['EMA_200'] = ta.ema(data_d1['close'], length=200)
    current_price_d1 = data_d1['close'].iloc[-1]
    ema_200_d1 = data_d1['EMA_200'].iloc[-1]
    
    # ADX(14) cho D1
    adx = ta.adx(data_d1['high'], data_d1['low'], data_d1['close'], length=14)
    data_d1 = pd.concat([data_d1, adx], axis=1)
    adx_value = data_d1['ADX_14'].iloc[-1] if 'ADX_14' in data_d1.columns else None
    
    # Pivot Points cho D1
    high_d1 = data_d1['high'].iloc[-1]
    low_d1 = data_d1['low'].iloc[-1]
    close_d1 = data_d1['close'].iloc[-1]
    pivot = (high_d1 + low_d1 + close_d1) / 3
    r1 = 2 * pivot - low_d1
    s1 = 2 * pivot - high_d1
    r2 = pivot + (high_d1 - low_d1)
    s2 = pivot - (high_d1 - low_d1)
    
    # Xác định xu hướng D1
    if pd.notna(ema_200_d1):
        trend_d1 = "TĂNG" if current_price_d1 > ema_200_d1 else "GIẢM"
        adx_strength = " (MẠNH)" if pd.notna(adx_value) and adx_value > 25 else " (YẾU)" if pd.notna(adx_value) and adx_value < 20 else ""
        adx_str = f"{adx_value:.2f}" if pd.notna(adx_value) else 'N/A'
        trend_d1_detail = f"Giá ({current_price_d1:.2f}) {'trên' if current_price_d1 > ema_200_d1 else 'dưới'} EMA200 ({ema_200_d1:.2f}). ADX={adx_str}{adx_strength}. Pivot={pivot:.2f}, S1={s1:.2f}, R1={r1:.2f}"
    else:
        trend_d1 = "KHÔNG RÕ"
        trend_d1_detail = "Chưa đủ dữ liệu để tính EMA200"
    
    # Tính toán chỉ báo cho H4
    macd = ta.macd(data_h4['close'], fast=12, slow=26, signal=9)
    data_h4 = pd.concat([data_h4, macd], axis=1)
    
    macd_value = data_h4['MACD_12_26_9'].iloc[-1]
    signal_value = data_h4['MACDs_12_26_9'].iloc[-1]
    
    # ADX(14) cho H4
    adx_h4 = ta.adx(data_h4['high'], data_h4['low'], data_h4['close'], length=14)
    data_h4 = pd.concat([data_h4, adx_h4], axis=1)
    adx_value_h4 = data_h4['ADX_14'].iloc[-1] if 'ADX_14' in data_h4.columns else None
    
    # Xác định xu hướng H4
    if pd.notna(macd_value) and pd.notna(signal_value):
        trend_h4 = "TĂNG" if macd_value > signal_value else "GIẢM"
        adx_info = f" (ADX={adx_value_h4:.2f})" if pd.notna(adx_value_h4) else ""
        trend_h4_detail = f"MACD ({macd_value:.2f}) {'trên' if macd_value > signal_value else 'dưới'} Signal ({signal_value:.2f}){adx_info}"
    else:
        trend_h4 = "KHÔNG RÕ"
        trend_h4_detail = "Chưa đủ dữ liệu để tính MACD"
    
    # Tính toán chỉ báo cho H1 (mới)
    data_h1['EMA_50'] = ta.ema(data_h1['close'], length=50)
    current_price_h1 = data_h1['close'].iloc[-1]
    ema_50_h1 = data_h1['EMA_50'].iloc[-1]
    
    # ADX(14) cho H1
    adx_h1 = ta.adx(data_h1['high'], data_h1['low'], data_h1['close'], length=14)
    data_h1 = pd.concat([data_h1, adx_h1], axis=1)
    adx_value_h1 = data_h1['ADX_14'].iloc[-1] if 'ADX_14' in data_h1.columns else None
    
    # Xác định xu hướng H1
    if pd.notna(ema_50_h1):
        trend_h1 = "TĂNG" if current_price_h1 > ema_50_h1 else "GIẢM"
        adx_info_h1 = f" (ADX={adx_value_h1:.2f})" if pd.notna(adx_value_h1) else ""
        trend_h1_detail = f"Giá ({current_price_h1:.2f}) {'trên' if current_price_h1 > ema_50_h1 else 'dưới'} EMA50 ({ema_50_h1:.2f}){adx_info_h1}"
    else:
        trend_h1 = "KHÔNG RÕ"
        trend_h1_detail = "Chưa đủ dữ liệu để tính EMA50"
    
    # Tính toán chỉ báo cho M30 (mới)
    data_m30['RSI_14'] = ta.rsi(data_m30['close'], length=14)
    rsi_value_m30 = data_m30['RSI_14'].iloc[-1]
    
    # Bollinger Bands cho M30
    bb = ta.bbands(data_m30['close'], length=20, std=2)
    data_m30 = pd.concat([data_m30, bb], axis=1)
    bb_upper = data_m30['BBU_20_2.0_2.0'].iloc[-1] if 'BBU_20_2.0_2.0' in data_m30.columns else None
    bb_lower = data_m30['BBL_20_2.0_2.0'].iloc[-1] if 'BBL_20_2.0_2.0' in data_m30.columns else None
    bb_middle = data_m30['BBM_20_2.0_2.0'].iloc[-1] if 'BBM_20_2.0_2.0' in data_m30.columns else None
    current_price_m30 = data_m30['close'].iloc[-1]
    
    # MACD cho M30 (thêm mới)
    macd_m30 = ta.macd(data_m30['close'], fast=12, slow=26, signal=9)
    data_m30 = pd.concat([data_m30, macd_m30], axis=1)
    macd_value_m30 = data_m30['MACD_12_26_9'].iloc[-1] if 'MACD_12_26_9' in data_m30.columns else None
    macd_signal_m30 = data_m30['MACDs_12_26_9'].iloc[-1] if 'MACDs_12_26_9' in data_m30.columns else None
    macd_hist_m30 = data_m30['MACDh_12_26_9'].iloc[-1] if 'MACDh_12_26_9' in data_m30.columns else None
    
    # Volume Analysis cho M30 (thêm mới)
    current_volume_m30 = data_m30['volume'].iloc[-1]
    avg_volume_m30 = data_m30['volume'].tail(20).mean()
    volume_ratio_m30 = current_volume_m30 / avg_volume_m30 if avg_volume_m30 > 0 else 1.0
    high_volume = volume_ratio_m30 > 1.5  # Volume cao hơn 50% trung bình
    
    # Tính ATR cho dynamic thresholds (thêm mới)
    atr_m30 = ta.atr(data_m30['high'], data_m30['low'], data_m30['close'], length=14)
    data_m30 = pd.concat([data_m30, atr_m30], axis=1)
    atr_value_m30 = data_m30['ATRr_14'].iloc[-1] if 'ATRr_14' in data_m30.columns else None
    
    # Dynamic RSI thresholds dựa trên volatility (thêm mới)
    if pd.notna(atr_value_m30):
        # ATR cao = volatility cao = nới rộng RSI thresholds
        if atr_value_m30 > 0.03:  # High volatility (>3%)
            rsi_oversold = 25
            rsi_overbought = 75
        else:  # Normal/low volatility
            rsi_oversold = 30
            rsi_overbought = 70
    else:
        rsi_oversold = 30
        rsi_overbought = 70
    
    bb_status = ""
    if pd.notna(bb_upper) and pd.notna(bb_lower):
        if current_price_m30 > bb_upper:
            bb_status = " - Giá vượt trên (quá mua)"
        elif current_price_m30 < bb_lower:
            bb_status = " - Giá dưới (quá bán)"
        else:
            bb_status = " - Giá trong dải"
    
    # Stochastic RSI cho M30
    stoch_rsi = ta.stochrsi(data_m30['close'], length=14, rsi_length=14, k=3, d=3)
    data_m30 = pd.concat([data_m30, stoch_rsi], axis=1)
    stoch_k = data_m30['STOCHRSIk_14_14_3_3'].iloc[-1] if 'STOCHRSIk_14_14_3_3' in data_m30.columns else None
    stoch_d = data_m30['STOCHRSId_14_14_3_3'].iloc[-1] if 'STOCHRSId_14_14_3_3' in data_m30.columns else None
    
    # CẢI TIẾN: Multi-indicator confirmation cho M30 signal
    signal_m30 = "TRUNG LẬP"
    signal_reason_m30 = ""
    buy_signals = 0
    sell_signals = 0
    
    # Signal 1: RSI với dynamic thresholds
    if pd.notna(rsi_value_m30):
        if rsi_value_m30 < rsi_oversold:
            buy_signals += 1
        elif rsi_value_m30 > rsi_overbought:
            sell_signals += 1
    
    # Signal 2: Stochastic RSI crossover
    if pd.notna(stoch_k) and pd.notna(stoch_d):
        if stoch_k > stoch_d and stoch_k < 20:  # Bullish crossover in oversold
            buy_signals += 1
        elif stoch_k < stoch_d and stoch_k > 80:  # Bearish crossover in overbought
            sell_signals += 1
    
    # Signal 3: MACD confirmation
    if pd.notna(macd_hist_m30):
        if macd_hist_m30 > 0 and pd.notna(macd_value_m30) and pd.notna(macd_signal_m30):
            if macd_value_m30 > macd_signal_m30:
                buy_signals += 1
        elif macd_hist_m30 < 0:
            if macd_value_m30 < macd_signal_m30:
                sell_signals += 1
    
    # Signal 4: Bollinger Bands position
    if pd.notna(bb_lower) and current_price_m30 < bb_lower:
        buy_signals += 1
    elif pd.notna(bb_upper) and current_price_m30 > bb_upper:
        sell_signals += 1
    
    # Signal 5: Volume confirmation (chỉ cộng thêm nếu volume cao)
    volume_confirmed = " (Volume " + ("cao ✓" if high_volume else "thấp") + ")"
    
    # Tổng hợp signal với confirmation
    if buy_signals >= 2:  # Cần ít nhất 2 indicators confirm
        signal_m30 = "MUA"
        stoch_k_str = f"{stoch_k:.2f}" if pd.notna(stoch_k) else "N/A"
        signal_reason_m30 = f"RSI={rsi_value_m30:.2f}, StochK={stoch_k_str}{bb_status}{volume_confirmed}"
    elif sell_signals >= 2:
        signal_m30 = "BÁN"
        stoch_k_str = f"{stoch_k:.2f}" if pd.notna(stoch_k) else "N/A"
        signal_reason_m30 = f"RSI={rsi_value_m30:.2f}, StochK={stoch_k_str}{bb_status}{volume_confirmed}"
    else:
        signal_m30 = "TRUNG LẬP"
        rsi_m30_str = f"{rsi_value_m30:.2f}" if pd.notna(rsi_value_m30) else "N/A"
        signal_reason_m30 = f"RSI={rsi_m30_str} (chưa đủ confirmation){bb_status}"
    
    # Tính toán chỉ báo cho M15
    data_m15['RSI_14'] = ta.rsi(data_m15['close'], length=14)
    rsi_value = data_m15['RSI_14'].iloc[-1]
    
    # ADX(14) cho M15
    adx_m15 = ta.adx(data_m15['high'], data_m15['low'], data_m15['close'], length=14)
    data_m15 = pd.concat([data_m15, adx_m15], axis=1)
    adx_value_m15 = data_m15['ADX_14'].iloc[-1] if 'ADX_14' in data_m15.columns else None
    plus_di_m15 = data_m15['DMP_14'].iloc[-1] if 'DMP_14' in data_m15.columns else None
    minus_di_m15 = data_m15['DMN_14'].iloc[-1] if 'DMN_14' in data_m15.columns else None
    
    # MACD cho M15 (thêm mới)
    macd_m15 = ta.macd(data_m15['close'], fast=12, slow=26, signal=9)
    data_m15 = pd.concat([data_m15, macd_m15], axis=1)
    macd_value_m15 = data_m15['MACD_12_26_9'].iloc[-1] if 'MACD_12_26_9' in data_m15.columns else None
    macd_signal_m15 = data_m15['MACDs_12_26_9'].iloc[-1] if 'MACDs_12_26_9' in data_m15.columns else None
    macd_hist_m15 = data_m15['MACDh_12_26_9'].iloc[-1] if 'MACDh_12_26_9' in data_m15.columns else None
    macd_hist_prev_m15 = data_m15['MACDh_12_26_9'].iloc[-2] if 'MACDh_12_26_9' in data_m15.columns and len(data_m15) > 1 else None
    
    # Volume Analysis cho M15 (thêm mới)
    current_volume_m15 = data_m15['volume'].iloc[-1]
    avg_volume_m15 = data_m15['volume'].tail(20).mean()
    volume_ratio_m15 = current_volume_m15 / avg_volume_m15 if avg_volume_m15 > 0 else 1.0
    high_volume_m15 = volume_ratio_m15 > 1.5
    
    # Tính ATR cho dynamic thresholds (thêm mới)
    atr_m15 = ta.atr(data_m15['high'], data_m15['low'], data_m15['close'], length=14)
    data_m15 = pd.concat([data_m15, atr_m15], axis=1)
    atr_value_m15 = data_m15['ATRr_14'].iloc[-1] if 'ATRr_14' in data_m15.columns else None
    
    # Dynamic RSI thresholds dựa trên volatility (thêm mới)
    if pd.notna(atr_value_m15):
        if atr_value_m15 > 0.03:  # High volatility
            rsi_oversold_m15 = 25
            rsi_overbought_m15 = 75
        else:
            rsi_oversold_m15 = 30
            rsi_overbought_m15 = 70
    else:
        rsi_oversold_m15 = 30
        rsi_overbought_m15 = 70
    
    # CẢI TIẾN: Multi-indicator confirmation cho M15 signal
    signal_m15 = "TRUNG LẬP"
    signal_reason = ""
    buy_signals_m15 = 0
    sell_signals_m15 = 0
    
    # Signal 1: RSI với dynamic thresholds
    if pd.notna(rsi_value):
        if rsi_value < rsi_oversold_m15:
            buy_signals_m15 += 1
        elif rsi_value > rsi_overbought_m15:
            sell_signals_m15 += 1
    
    # Signal 2: MACD crossover và histogram
    macd_crossover_bullish = False
    macd_crossover_bearish = False
    if pd.notna(macd_hist_m15) and pd.notna(macd_hist_prev_m15):
        # Bullish crossover: hist từ âm sang dương
        if macd_hist_prev_m15 < 0 and macd_hist_m15 > 0:
            macd_crossover_bullish = True
            buy_signals_m15 += 2  # MACD crossover mạnh hơn = 2 điểm
        # Bearish crossover: hist từ dương sang âm
        elif macd_hist_prev_m15 > 0 and macd_hist_m15 < 0:
            macd_crossover_bearish = True
            sell_signals_m15 += 2
        # Histogram tăng/giảm (xu hướng)
        elif macd_hist_m15 > macd_hist_prev_m15 and macd_hist_m15 > 0:
            buy_signals_m15 += 1
        elif macd_hist_m15 < macd_hist_prev_m15 and macd_hist_m15 < 0:
            sell_signals_m15 += 1
    
    # Signal 3: ADX trend strength + DI direction
    adx_strong = pd.notna(adx_value_m15) and adx_value_m15 > 25
    adx_strength_m15 = ""
    if pd.notna(adx_value_m15):
        if adx_value_m15 > 25:
            adx_strength_m15 = " - Xu hướng MẠNH"
        elif adx_value_m15 < 20:
            adx_strength_m15 = " - Xu hướng YẾU"
        else:
            adx_strength_m15 = " - Xu hướng TRUNG BÌNH"
    
    if pd.notna(plus_di_m15) and pd.notna(minus_di_m15) and adx_strong:
        if plus_di_m15 > minus_di_m15:
            buy_signals_m15 += 1
        elif minus_di_m15 > plus_di_m15:
            sell_signals_m15 += 1
    
    # Signal 4: Volume confirmation (chỉ cộng thêm nếu volume cao)
    volume_confirmed_m15 = " (Volume " + ("cao ✓" if high_volume_m15 else "thấp") + ")"
    
    # Tổng hợp signal với confirmation
    if buy_signals_m15 >= 2:  # Cần ít nhất 2 signals
        signal_m15 = "MUA"
        signal_reason = f"RSI={rsi_value:.2f}"
        if macd_crossover_bullish:
            signal_reason += ", MACD Golden Cross ✓"
        signal_reason += adx_strength_m15 + volume_confirmed_m15
    elif sell_signals_m15 >= 2:
        signal_m15 = "BÁN"
        signal_reason = f"RSI={rsi_value:.2f}"
        if macd_crossover_bearish:
            signal_reason += ", MACD Death Cross ✓"
        signal_reason += adx_strength_m15 + volume_confirmed_m15
    else:
        signal_m15 = "TRUNG LẬP"
        rsi_m15_str = f"{rsi_value:.2f}" if pd.notna(rsi_value) else "N/A"
        signal_reason = f"RSI={rsi_m15_str} (chưa đủ confirmation)"
        signal_reason += adx_strength_m15
    
    # CẢI TIẾN: Support/Resistance từ swing high/low (thay vì chỉ min/max)
    # Tìm swing lows (local minimums) cho support
    def find_swing_lows(data, window=5):
        """Tìm các điểm swing low (local minimum)"""
        swing_lows = []
        for i in range(window, len(data) - window):
            if data['low'].iloc[i] == data['low'].iloc[i-window:i+window+1].min():
                swing_lows.append(data['low'].iloc[i])
        return swing_lows if swing_lows else [data['low'].min()]
    
    # Tìm swing highs (local maximums) cho resistance
    def find_swing_highs(data, window=5):
        """Tìm các điểm swing high (local maximum)"""
        swing_highs = []
        for i in range(window, len(data) - window):
            if data['high'].iloc[i] == data['high'].iloc[i-window:i+window+1].max():
                swing_highs.append(data['high'].iloc[i])
        return swing_highs if swing_highs else [data['high'].max()]
    
    # Tính support/resistance từ swing points
    swing_lows_m15 = find_swing_lows(data_m15.tail(50))  # Last 50 candles
    swing_highs_m15 = find_swing_highs(data_m15.tail(50))
    swing_lows_m30 = find_swing_lows(data_m30.tail(50))
    swing_highs_m30 = find_swing_highs(data_m30.tail(50))
    
    # Support = trung bình của 2-3 swing lows gần nhất
    support_m15 = float(sum(sorted(swing_lows_m15)[-3:]) / min(3, len(swing_lows_m15)))
    resistance_m15 = float(sum(sorted(swing_highs_m15)[-3:]) / min(3, len(swing_highs_m15)))
    
    support_m30 = float(sum(sorted(swing_lows_m30)[-3:]) / min(3, len(swing_lows_m30)))
    resistance_m30 = float(sum(sorted(swing_highs_m30)[-3:]) / min(3, len(swing_highs_m30)))
    
    
    # SCALPING LOGIC: Tập trung vào H1, M30, M15 (D1, H4 chỉ là tham khảo)
    optimal_long_entry = None
    optimal_short_entry = None
    entry_confidence = "THẤP"
    
    # Tính optimal entry cho LONG (mua) - SCALPING FOCUS
    # Priority 1: H1 + M30 + M15 đồng thuận (QUAN TRỌNG NHẤT)
    if trend_h1 == "TĂNG" and signal_m30 == "MUA" and signal_m15 == "MUA":
        # Triple confirmation H1+M30+M15 - Perfect scalping setup
        entry_zones = [support_m30, bb_lower if pd.notna(bb_lower) else None, support_m15]
        entry_zones = [z for z in entry_zones if z is not None]
        if entry_zones:
            optimal_long_entry = float(min(entry_zones))
            entry_confidence = "RẤT CAO"  # Best for scalping
    
    # Priority 2: H1 + M30 hoặc H1 + M15 (2 trong 3)
    elif trend_h1 == "TĂNG" and (signal_m30 == "MUA" or signal_m15 == "MUA"):
        entry_zones = [support_m30, bb_lower if pd.notna(bb_lower) else None]
        entry_zones = [z for z in entry_zones if z is not None]
        if entry_zones:
            optimal_long_entry = float(min(entry_zones))
            entry_confidence = "CAO"
    
    # Priority 3: M30 + M15 đồng thuận (không cần H1)
    elif signal_m30 == "MUA" and signal_m15 == "MUA":
        if pd.notna(bb_lower):
            optimal_long_entry = float(bb_lower)
            entry_confidence = "TRUNG BÌNH"
    
    # Priority 4: Chỉ M15 hoặc M30 (rủi ro cao hơn)
    elif signal_m15 == "MUA" or signal_m30 == "MUA":
        if pd.notna(bb_lower):
            optimal_long_entry = float(bb_lower)
            entry_confidence = "THẤP"
    
    # Tính optimal entry cho SHORT (bán) - SCALPING FOCUS
    # Priority 1: H1 + M30 + M15 đồng thuận
    if trend_h1 == "GIẢM" and signal_m30 == "BÁN" and signal_m15 == "BÁN":
        # Triple confirmation - Perfect scalping setup
        entry_zones = [resistance_m30, bb_upper if pd.notna(bb_upper) else None, resistance_m15]
        entry_zones = [z for z in entry_zones if z is not None]
        if entry_zones:
            optimal_short_entry = float(max(entry_zones))
            entry_confidence = "RẤT CAO"
    
    # Priority 2: H1 + M30 hoặc H1 + M15
    elif trend_h1 == "GIẢM" and (signal_m30 == "BÁN" or signal_m15 == "BÁN"):
        entry_zones = [resistance_m30, bb_upper if pd.notna(bb_upper) else None]
        entry_zones = [z for z in entry_zones if z is not None]
        if entry_zones:
            optimal_short_entry = float(max(entry_zones))
            entry_confidence = "CAO"
    
    # Priority 3: M30 + M15 đồng thuận
    elif signal_m30 == "BÁN" and signal_m15 == "BÁN":
        if pd.notna(bb_upper):
            optimal_short_entry = float(bb_upper)
            entry_confidence = "TRUNG BÌNH"
    
    # Priority 4: Chỉ M15 hoặc M30
    elif signal_m15 == "BÁN" or signal_m30 == "BÁN":
        if pd.notna(bb_upper):
            optimal_short_entry = float(bb_upper)
            entry_confidence = "THẤP"
    
    # Tổng hợp kết quả
    result = {
        "source": "LogicBot",
        "trend_D1": trend_d1,
        "trend_D1_detail": trend_d1_detail,
        "trend_H4": trend_h4,
        "trend_H4_detail": trend_h4_detail,
        "trend_H1": trend_h1,
        "trend_H1_detail": trend_h1_detail,
        "signal_M30": signal_m30,
        "signal_M30_detail": signal_reason_m30,
        "signal_M15": signal_m15,
        "reason": signal_reason,
        "optimal_long_entry": optimal_long_entry,
        "optimal_short_entry": optimal_short_entry,
        "entry_confidence": entry_confidence,  # Thêm mới: độ tin cậy của entry
        "indicators": {
            "D1_price": float(current_price_d1),
            "D1_EMA200": float(ema_200_d1) if pd.notna(ema_200_d1) else None,
            "D1_ADX": float(adx_value) if pd.notna(adx_value) else None,
            "D1_Pivot": float(pivot) if pd.notna(pivot) else None,
            "D1_R1": float(r1) if pd.notna(r1) else None,
            "D1_S1": float(s1) if pd.notna(s1) else None,
            "D1_R2": float(r2) if pd.notna(r2) else None,
            "D1_S2": float(s2) if pd.notna(s2) else None,
            "H4_MACD": float(macd_value) if pd.notna(macd_value) else None,
            "H4_Signal": float(signal_value) if pd.notna(signal_value) else None,
            "H4_ADX": float(adx_value_h4) if pd.notna(adx_value_h4) else None,
            "H1_price": float(current_price_h1),
            "H1_EMA50": float(ema_50_h1) if pd.notna(ema_50_h1) else None,
            "H1_ADX": float(adx_value_h1) if pd.notna(adx_value_h1) else None,
            "M30_RSI": float(rsi_value_m30) if pd.notna(rsi_value_m30) else None,
            "M30_MACD": float(macd_value_m30) if pd.notna(macd_value_m30) else None,  # Thêm mới
            "M30_MACD_Signal": float(macd_signal_m30) if pd.notna(macd_signal_m30) else None,  # Thêm mới
            "M30_MACD_Hist": float(macd_hist_m30) if pd.notna(macd_hist_m30) else None,  # Thêm mới
            "M30_Volume_Ratio": float(volume_ratio_m30),  # Thêm mới
            "M30_ATR": float(atr_value_m30) if pd.notna(atr_value_m30) else None,  # Thêm mới
            "M30_BB_Upper": float(bb_upper) if pd.notna(bb_upper) else None,
            "M30_BB_Middle": float(bb_middle) if pd.notna(bb_middle) else None,
            "M30_BB_Lower": float(bb_lower) if pd.notna(bb_lower) else None,
            "M30_StochK": float(stoch_k) if pd.notna(stoch_k) else None,
            "M30_StochD": float(stoch_d) if pd.notna(stoch_d) else None,
            "M15_RSI": float(rsi_value) if pd.notna(rsi_value) else None,
            "M15_MACD": float(macd_value_m15) if pd.notna(macd_value_m15) else None,  # Thêm mới
            "M15_MACD_Signal": float(macd_signal_m15) if pd.notna(macd_signal_m15) else None,  # Thêm mới
            "M15_MACD_Hist": float(macd_hist_m15) if pd.notna(macd_hist_m15) else None,  # Thêm mới
            "M15_Volume_Ratio": float(volume_ratio_m15),  # Thêm mới
            "M15_ATR": float(atr_value_m15) if pd.notna(atr_value_m15) else None,  # Thêm mới
            "M15_ADX": float(adx_value_m15) if pd.notna(adx_value_m15) else None,
            "M15_Plus_DI": float(plus_di_m15) if pd.notna(plus_di_m15) else None,  # Thêm mới
            "M15_Minus_DI": float(minus_di_m15) if pd.notna(minus_di_m15) else None,  # Thêm mới
            "M15_Support": support_m15,
            "M15_Resistance": resistance_m15,
            "M30_Support": support_m30,
            "M30_Resistance": resistance_m30
        }
    }
    
    return result
