import os
import json
import google.generativeai as genai
from typing import Dict
import httpx
import asyncio


async def get_current_price(symbol: str) -> float:
    """Lấy giá hiện tại từ Binance"""
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"https://api.binance.com/api/v3/ticker/price?symbol={symbol}",
                timeout=10
            )
            data = response.json()
            return float(data["price"])
    except Exception as e:
        print(f"⚠️  Lỗi lấy giá: {e}")
        return 0.0


def get_final_conclusion(logic_result_json: Dict, vision_result: Dict, current_price: float = 0.0) -> Dict:
    """
    Tổng hợp kết quả từ Logic Bot và Vision Bot để đưa ra kết luận cuối cùng
    
    Args:
        logic_result_json: Kết quả phân tích từ Logic Bot
        vision_result: Dictionary chứa analysis text và charts base64
        current_price: Giá hiện tại
    
    Returns:
        Dictionary chứa kết luận cuối cùng
    """
    
    # Extract text analysis từ vision_result
    vision_result_text = vision_result.get("analysis", "") if isinstance(vision_result, dict) else vision_result
    
    # Load .env
    from dotenv import load_dotenv
    env_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), '.env')
    load_dotenv(env_path)
    
    # Khởi tạo Gemini client
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key or api_key == "YOUR_API_KEY_HERE":
        return {
            "final_signal": "LỖI",
            "conclusion": "GOOGLE_API_KEY chưa được cấu hình trong file .env",
            "consensus": False
        }
    
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-2.5-flash")
    
    # Tạo prompt tổng hợp
    prompt = f"""TASK: Analyze crypto and give SMART trading recommendation with LIMIT orders.

CURRENT PRICE: {current_price}

INPUT 1 (Technical indicators with optimal entry zones):
{json.dumps(logic_result_json, ensure_ascii=False, indent=2)}

INPUT 2 (Chart analysis):
{vision_result_text}

IMPORTANT RULES FOR ORDER TYPE (SCALPING STRATEGY - Focus on H1, M30, M15):

CONFIDENCE LEVELS:
- RẤT CAO: H1 + M30 + M15 all agree (Best scalping setup)
- CAO: H1 + (M30 or M15) agree
- TRUNG BÌNH: M30 + M15 agree (no H1)
- THẤP: Only M15 or M30 signals

ENTRY DECISION:
1. If entry_confidence is "RẤT CAO" or "CAO":
   - LONG: Check if current_price > optimal_long_entry + 0.5%
     → YES: "LONG LIMIT" at optimal_long_entry
     → NO: "LONG MARKET" at current_price
   - SHORT: Check if current_price < optimal_short_entry - 0.5%
     → YES: "SHORT LIMIT" at optimal_short_entry
     → NO: "SHORT MARKET" at current_price

2. If entry_confidence is "TRUNG BÌNH":
   - Can enter but with tighter SL (2% instead of 3%)
   - Same logic as above

3. If entry_confidence is "THẤP":
   - Be cautious, consider "CHỜ ĐỢI" unless very strong chart signals
   
4. If no optimal entry or confidence too low:
   - Use "CHỜ ĐỢI"

SCALPING RISK MANAGEMENT:
- High confidence: SL 3%, TP 5%
- Medium confidence: SL 2%, TP 4%
- Low confidence: Consider "CHỜ ĐỢI" or very tight SL 1.5%, TP 3%
- CHỜ ĐỢI: entry_price = 0, stop_loss = 0, take_profit = 0

MUST OUTPUT EXACTLY THIS JSON FORMAT (pure JSON, no markdown):
{{"final_signal": "LONG LIMIT", "conclusion": "reason in Vietnamese", "consensus": true, "entry_price": {current_price}, "stop_loss": {current_price * 0.97}, "take_profit": {current_price * 1.05}}}

VALID final_signal values: "LONG LIMIT", "LONG MARKET", "SHORT LIMIT", "SHORT MARKET", "CHỜ ĐỢI"

OUTPUT VALID JSON:"""

    # Gọi Gemini API với response_mime_type để ép JSON format
    response = model.generate_content(
        prompt,
        generation_config=genai.types.GenerationConfig(
            temperature=0.1,
            response_mime_type="application/json"
        )
    )
    
    # Parse kết quả
    try:
        result_text = response.text.strip()
        
        # Nếu Gemini trả về text kèm JSON, extract JSON
        if result_text.startswith("```json"):
            result_text = result_text[7:]  # Loại bỏ ```json
        if result_text.startswith("```"):
            result_text = result_text[3:]  # Loại bỏ ```
        if result_text.endswith("```"):
            result_text = result_text[:-3]  # Loại bỏ ``` ở cuối
        
        result_text = result_text.strip()
        
        # Tìm JSON object trong text
        start_idx = result_text.find('{')
        end_idx = result_text.rfind('}') + 1
        
        if start_idx != -1 and end_idx > start_idx:
            json_str = result_text[start_idx:end_idx]
            result = json.loads(json_str)
        else:
            result = json.loads(result_text)
        
        # Validate kết quả
        if "final_signal" not in result:
            result["final_signal"] = "CHỜ ĐỢI"
        if "conclusion" not in result:
            result["conclusion"] = "Không thể tổng hợp kết quả"
        if "consensus" not in result:
            result["consensus"] = False
        
        # Xử lý entry_price, stop_loss, take_profit dựa trên loại lệnh
        signal = result.get("final_signal", "CHỜ ĐỢI")
        entry = result.get("entry_price", 0)
        
        # Nếu AI không trả về entry_price hợp lệ, tính toán lại
        if entry == 0 or not entry:
            if "LONG" in signal:
                # Kiểm tra optimal_long_entry từ logic_result
                optimal_entry = logic_result_json.get("optimal_long_entry")
                if optimal_entry and current_price > optimal_entry * 1.01:
                    entry = optimal_entry
                    result["final_signal"] = "LONG LIMIT"
                else:
                    entry = current_price
                    result["final_signal"] = "LONG MARKET"
            elif "SHORT" in signal:
                optimal_entry = logic_result_json.get("optimal_short_entry")
                if optimal_entry and current_price < optimal_entry * 0.99:
                    entry = optimal_entry
                    result["final_signal"] = "SHORT LIMIT"
                else:
                    entry = current_price
                    result["final_signal"] = "SHORT MARKET"
            else:
                entry = current_price
        
        result["entry_price"] = round(entry, 8)
        
        # Tính toán SL và TP với tỷ lệ mới (3% SL, 5% TP)
        if "LONG" in signal:
            result["stop_loss"] = round(entry * 0.97, 8)  # -3%
            result["take_profit"] = round(entry * 1.05, 8)  # +5%
        elif "SHORT" in signal:
            result["stop_loss"] = round(entry * 1.03, 8)  # +3%
            result["take_profit"] = round(entry * 0.95, 8)  # -5%
        else:
            result["stop_loss"] = 0
            result["take_profit"] = 0
            
        return result
        
    except json.JSONDecodeError as e:
        print(f"⚠️  Lỗi parse JSON: {e}")
        print(f"Response text: {response.text[:200]}")
        return {
            "final_signal": "CHỜ ĐỢI",
            "conclusion": "Synthesizer tạm thời không thể xử lý. Thử lại sau.",
            "consensus": False
        }
