"""
Test một model Gemini cụ thể với text và image
Usage: python test_model.py <model_name>
Example: python test_model.py gemini-1.5-flash
"""
import sys
import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    print("❌ GOOGLE_API_KEY không tìm thấy")
    exit(1)

genai.configure(api_key=api_key)

# Get model name from argument
if len(sys.argv) < 2:
    print("❌ Vui lòng cung cấp tên model")
    print("Usage: python test_model.py <model_name>")
    print("Example: python test_model.py gemini-1.5-flash")
    exit(1)

model_name = sys.argv[1]

print(f"🧪 Testing model: {model_name}\n")
print("=" * 80)

try:
    model = genai.GenerativeModel(model_name)
    
    # Test 1: Simple text generation
    print("\n📝 TEST 1: Text Generation")
    print("-" * 80)
    response = model.generate_content("Say hello in Vietnamese")
    print(f"✅ Response: {response.text}")
    
    # Test 2: JSON output
    print("\n📊 TEST 2: JSON Output")
    print("-" * 80)
    response = model.generate_content(
        "Return a JSON with keys: name, value. Set name='test' and value=123",
        generation_config=genai.types.GenerationConfig(
            temperature=0.1,
            response_mime_type="application/json"
        )
    )
    print(f"✅ JSON Response: {response.text}")
    
    # Test 3: Vision (if image exists)
    print("\n🖼️  TEST 3: Vision Analysis")
    print("-" * 80)
    
    # Check if charts exist
    import glob
    charts = glob.glob("charts/*.png")
    
    if charts:
        import base64
        chart_path = charts[0]
        print(f"Using chart: {chart_path}")
        
        with open(chart_path, "rb") as f:
            image_data = base64.b64encode(f.read()).decode('utf-8')
        
        response = model.generate_content([
            "Describe this chart in one sentence",
            {
                "mime_type": "image/png",
                "data": image_data
            }
        ])
        print(f"✅ Vision Response: {response.text}")
    else:
        print("⚠️  No charts found in charts/ directory. Skipping vision test.")
    
    print("\n" + "=" * 80)
    print(f"✅ Model '{model_name}' hoạt động tốt!\n")
    
except Exception as e:
    print(f"\n❌ Lỗi khi test model '{model_name}':")
    print(f"Error: {str(e)}\n")
    print("💡 Model này có thể không tồn tại hoặc không hỗ trợ generateContent")
    print("Chạy: python check_models.py để xem danh sách models khả dụng")
