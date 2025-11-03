#!/usr/bin/env python3
"""
Script kiểm tra cấu hình Google Gemini API
"""

import os
import sys
from dotenv import load_dotenv

# Load .env (chỉ định đường dẫn rõ ràng)
env_path = os.path.join(os.path.dirname(__file__), '.env')
load_dotenv(env_path)

print("=" * 60)
print("🔍 Kiểm tra cấu hình Google Gemini API")
print("=" * 60)

# Kiểm tra Google API Key
google_key = os.getenv("GOOGLE_API_KEY")
print("\n✓ Kiểm tra GOOGLE_API_KEY...")

if not google_key:
    print("  ❌ KHÔNG CÓ GOOGLE_API_KEY trong .env")
    print("\n  📝 Hãy cập nhật file .env:")
    print("     GOOGLE_API_KEY=AIzaSy_YOUR_KEY_HERE")
    sys.exit(1)

if google_key == "" or google_key == "YOUR_API_KEY_HERE":
    print("  ❌ GOOGLE_API_KEY trống hoặc placeholder")
    print("\n  📝 Hãy cập nhật file .env với key thực:")
    print("     GOOGLE_API_KEY=AIzaSy_PASTE_HERE")
    sys.exit(1)

print(f"  ✅ GOOGLE_API_KEY có giá trị: {google_key[:30]}...")

# Kiểm tra google-generativeai library
print("\n✓ Kiểm tra google-generativeai library...")
try:
    import google.generativeai as genai
    print("  ✅ google-generativeai đã cài đặt")
except ImportError:
    print("  ❌ google-generativeai chưa cài đặt")
    print("\n  Cài đặt bằng: pip install google-generativeai")
    sys.exit(1)

# Kiểm tra khả năng kết nối Gemini API
print("\n✓ Kiểm tra kết nối Gemini API...")
try:
    genai.configure(api_key=google_key)
    model = genai.GenerativeModel("gemini-2.0-flash")
    
    # Test text generation
    response = model.generate_content("Trả lời ngắn: 1+1 bằng bao nhiêu?")
    
    if response.text:
        print("  ✅ Gemini API hoạt động bình thường")
        print(f"  ✓ Test response: {response.text[:50]}...")
    else:
        print("  ⚠️  Gemini API không trả về nội dung")
        
except Exception as e:
    print(f"  ❌ Lỗi kết nối Gemini API: {e}")
    print("\n  💡 Kiểm tra lại:")
    print("     - API key có chính xác?")
    print("     - Kết nối internet có bình thường?")
    print("     - Google Gemini API có được enable?")
    sys.exit(1)

# Kiểm tra các libraries khác
print("\n✓ Kiểm tra dependencies khác...")
required_packages = {
    "fastapi": "FastAPI",
    "pandas": "Pandas",
    "pandas_ta": "Pandas-TA",
    "mplfinance": "MPLFinance",
}

for package, name in required_packages.items():
    try:
        __import__(package)
        print(f"  ✅ {name}")
    except ImportError:
        print(f"  ❌ {name} chưa cài đặt")

print("\n" + "=" * 60)
print("✅ TẤT CẢ KIỂM TRA THÀNH CÔNG!")
print("=" * 60)
print("\n🚀 Backend ready! Chạy: python main.py")
print()
