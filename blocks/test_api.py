"""
测试 Vercel API 是否正常工作
"""
import requests
import json
def test_api():
    # 假设您的 Vercel 域名是：https://perler-pattern-generator.vercel.app
    base_url = "https://perler-pattern-generator.vercel.app"
    
    print("🚀 测试 Vercel API...")
    
    # 1. 测试色卡 API
    print("📊 测试色卡 API...")
    try:
        colors_response = requests.get(f"{base_url}/api/colors")
        print(f"状态码: {colors_response.status_code}")
        if colors_response.status_code == 200:
            colors = colors_response.json()
            print(f"✅ 色卡 API 正常，返回 {len(colors)} 种颜色")
        else:
            print(f"❌ 色卡 API 失败: {colors_response.text}")
    except Exception as e:
        print(f"❌ 色卡 API 异常: {e}")
    
    # 2. 测试处理 API 能否接受请求
    print("📊 测试处理 API 预检...")
    try:
        test_response = requests.options(f"{base_url}/api/process")
        print(f"预检状态码: {test_response.status_code}")
        if test_response.status_code == 200:
            print("✅ CORS 预检正常")
    except Exception as e:
        print(f"❌ 预检异常: {e}")
    
    # 3. 测试首页是否能访问
    print("📊 测试首页...")
    try:
        index_response = requests.get(base_url)
        print(f"首页状态码: {index_response.status_code}")
        if index_response.status_code == 200:
            print("✅ 首页正常访问")
        else:
            print(f"❌ 首页访问失败: {index_response.status_code}")
    except Exception as e:
        print(f"❌ 首页异常: {e}")
if __name__ == "__main__":
    test_api()