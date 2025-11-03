import os
import base64
import google.generativeai as genai
import pandas as pd
from typing import Dict
from utils.chart_generator import create_chart_image


def analyze_vision(symbol: str, data_d1: pd.DataFrame, data_h4: pd.DataFrame, data_h1: pd.DataFrame, data_m30: pd.DataFrame, data_m15: pd.DataFrame) -> dict:
    """
    Phân tích biểu đồ bằng AI Vision (Luồng C - Vision)
    
    Args:
        symbol: Tên cặp giao dịch
        data_d1: DataFrame khung D1
        data_h4: DataFrame khung H4
        data_h1: DataFrame khung H1 (mới)
        data_m30: DataFrame khung M30 (mới)
        data_m15: DataFrame khung M15
    
    Returns:
        Dictionary chứa phân tích text và base64 images
    """
    
    # Load .env
    from dotenv import load_dotenv
    env_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), '.env')
    load_dotenv(env_path)
    
    # Tạo 5 biểu đồ
    chart_d1_path = create_chart_image(data_d1, symbol, "D1")
    chart_h4_path = create_chart_image(data_h4, symbol, "H4")
    chart_h1_path = create_chart_image(data_h1, symbol, "H1")
    chart_m30_path = create_chart_image(data_m30, symbol, "M30")

    chart_m15_path = create_chart_image(data_m15, symbol, "M15")
    
    try:
        # Đọc và encode ảnh thành base64
        def encode_image(image_path):
            with open(image_path, "rb") as image_file:
                return base64.b64encode(image_file.read()).decode('utf-8')
        
        image_d1_base64 = encode_image(chart_d1_path)
        image_h4_base64 = encode_image(chart_h4_path)
        image_h1_base64 = encode_image(chart_h1_path)
        image_m30_base64 = encode_image(chart_m30_path)
        image_m15_base64 = encode_image(chart_m15_path)
        
        # Khởi tạo Gemini client
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key or api_key == "YOUR_API_KEY_HERE":
            return "ERROR: GOOGLE_API_KEY chưa được cấu hình trong file .env"
        
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-2.5-flash")
        
        # Prompt cho Vision AI
        prompt = """Bạn là chuyên gia phân tích kỹ thuật crypto với nhiều năm kinh nghiệm.

Tôi cung cấp cho bạn 5 biểu đồ nến của cùng một cặp giao dịch ở các khung thời gian khác nhau:
1. D1 (Daily) - Xu hướng chính dài hạn
2. H4 (4 Hours) - Cấu trúc và xu hướng trung hạn
3. H1 (1 Hour) - Xu hướng trung hạn
4. M30 (30 Minutes) - Tín hiệu trung hạn-ngắn hạn
5. M15 (15 Minutes) - Tín hiệu entry ngắn hạn

Nhiệm vụ của bạn:
1. Nhận diện các mẫu hình nến (candlestick patterns) quan trọng
2. Xác định xu hướng tổng thể (uptrend, downtrend, sideways)
3. Tìm các vùng hỗ trợ/kháng cự quan trọng
4. Đánh giá momentum và áp lực mua/bán
5. Đưa ra nhận định về khả năng di chuyển giá trong tương lai gần

Hãy viết phân tích ngắn gọn (4-6 câu), tập trung vào các điểm quan trọng nhất."""

        # Gọi Gemini Vision API với base64 encoded images
        response = model.generate_content(
            [
                prompt,
                {
                    "mime_type": "image/png",
                    "data": image_d1_base64,
                },
                {
                    "mime_type": "image/png",
                    "data": image_h4_base64,
                },
                {
                    "mime_type": "image/png",
                    "data": image_h1_base64,
                },
                {
                    "mime_type": "image/png",
                    "data": image_m30_base64,
                },
                {
                    "mime_type": "image/png",
                    "data": image_m15_base64,
                }
            ]
        )
        
        vision_analysis = response.text
        
        # Trả về cả text analysis và base64 images
        return {
            "analysis": vision_analysis,
            "charts": {
                "D1": f"data:image/png;base64,{image_d1_base64}",
                "H4": f"data:image/png;base64,{image_h4_base64}",
                "H1": f"data:image/png;base64,{image_h1_base64}",
                "M30": f"data:image/png;base64,{image_m30_base64}",
                "M15": f"data:image/png;base64,{image_m15_base64}"
            }
        }
        
    finally:
        # Xóa các file ảnh tạm
        for path in [chart_d1_path, chart_h4_path, chart_h1_path, chart_m30_path, chart_m15_path]:
            try:
                if os.path.exists(path):
                    os.remove(path)
            except Exception as e:
                print(f"Không thể xóa file {path}: {e}")
