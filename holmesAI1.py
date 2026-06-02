import os
import time
import requests

def run_agent():
    # Lấy API Key từ biến môi trường trên Railpack
    api_key = os.getenv("HOLMES_API_KEY")
    url = "https://coder.holmesai.xyz/v1/messages"
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    # Mệnh lệnh cho AI Agent
    payload = {
        "model": "claude-sonnet-4-6",
        "messages": [
            {
                "role": "user", 
                "content": "Hãy phân tích xu hướng công nghệ 2026 và đề xuất nội dung đăng bài trên mạng xã hội."
            }
        ]
    }

    try:
        # Thêm timeout=120 giây để cho server có thời gian xử lý
        response = requests.post(url, json=payload, headers=headers, timeout=120)
        print(f"Phản hồi từ Agent: {response.status_code}")
        print(f"Nội dung: {response.text}")
    except requests.exceptions.Timeout:
        print("Lỗi: Server xử lý quá lâu (Timeout). Đang thử lại sau.")
    except Exception as e:
        print(f"Lỗi kết nối: {e}")

if __name__ == "__main__":
    print("Agent bắt đầu khởi động chế độ tự động...")
    # Vòng lặp vĩnh cửu giúp Agent chạy liên tục trên Railpack
    while True:
        try:
            run_agent()
            print("Đã hoàn thành lượt chạy. Nghỉ 1 tiếng...")
            time.sleep(3600) # Nghỉ 3600 giây (1 tiếng)
        except Exception as e:
            print(f"Lỗi trong vòng lặp: {e}")
            time.sleep(60) # Nếu lỗi, nghỉ 1 phút rồi thử lại