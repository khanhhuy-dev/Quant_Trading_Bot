"""
Script kiểm tra các model Gemini còn hoạt động
"""
import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure API
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    print("❌ GOOGLE_API_KEY không tìm thấy trong .env")
    exit(1)

genai.configure(api_key=api_key)

print("🔍 Đang kiểm tra các model Gemini khả dụng...\n")
print("=" * 80)

# Lấy danh sách tất cả models
models = genai.list_models()

print("\n📋 DANH SÁCH TẤT CẢ MODELS:\n")
for model in models:
    print(f"Model: {model.name}")
    print(f"  Display Name: {model.display_name}")
    print(f"  Description: {model.description}")
    print(f"  Supported Methods: {', '.join(model.supported_generation_methods)}")
    print(f"  Input Token Limit: {model.input_token_limit}")
    print(f"  Output Token Limit: {model.output_token_limit}")
    print("-" * 80)

print("\n✅ MODELS HỖ TRỢ generateContent (dùng được cho Vision):\n")
vision_models = [m for m in models if 'generateContent' in m.supported_generation_methods]
for model in vision_models:
    print(f"✓ {model.name}")
    print(f"  → {model.display_name}")
    print()

print("\n🎯 MODELS KHUYÊN DÙNG CHO DỰ ÁN:\n")
print("1. gemini-1.5-flash - Nhanh, rẻ, tốt cho production")
print("2. gemini-1.5-pro - Chính xác hơn nhưng chậm và đắt hơn")
print("3. gemini-2.0-flash-exp - Experimental, tính năng mới nhất")
print("\n" + "=" * 80)
print("\n💡 Để test model cụ thể, chạy: python test_model.py <model_name>")
