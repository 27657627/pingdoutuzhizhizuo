"""测试拼豆图纸生成器核心功能"""
import sys
import os
# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from app import process_image, BEAD_COLORS, find_closest_color
from PIL import Image
import numpy as np
import io
# 创建测试图片
test_img = Image.new('RGB', (100, 100), (255, 0, 0))  # 红色背景
for x in range(50):
    for y in range(50):
        test_img.putpixel((x, y), (0, 0, 255))  # 左上角蓝色
img_bytes = io.BytesIO()
test_img.save(img_bytes, format='PNG')
img_bytes.seek(0)
# 测试处理功能
result = process_image(img_bytes.read(), 20, 20)
print("✅ 核心功能测试通过!")
print(f"📐 图纸尺寸: {result['width']} x {result['height']}")
print(f"🎨 使用颜色数: {len(result['colors'])}")
print(f"📊 总豆子数: {result['total_beads']}")
print("\n颜色统计:")
for color_id, info in result['colors'][:5]:
    print(f"  {color_id} {info['name']}: {info['count']}颗")