import sys
import os
# 自动定位 app.py 所在目录（兼容 blocks 子目录运行环境）
cwd = os.getcwd()
target_dir = cwd if os.path.exists(os.path.join(cwd, 'app.py')) else os.path.join(cwd, '..')
sys.path.insert(0, target_dir)
print(f"📂 工作目录: {target_dir}")
try:
    from app import process_image, BEAD_COLORS
    from PIL import Image
    import io
    # 1. 创建测试图片 (红蓝渐变)
    test_img = Image.new('RGB', (100, 100), (255, 0, 0))
    for x in range(50):
        for y in range(50):
            test_img.putpixel((x, y), (0, 0, 255))
            
    buf = io.BytesIO()
    test_img.save(buf, format='PNG')
    buf.seek(0)
    # 2. 调用核心处理函数
    print("⚙️ 开始处理测试图片...")
    result = process_image(buf.read(), 20, 20)
    # 3. 验证输出
    assert result['width'] == 20 and result['height'] == 20
    assert len(result['colors']) > 0
    assert result['total_beads'] == 400
    
    print("✅ 核心算法验证通过!")
    print(f"📐 输出网格: {result['width']} x {result['height']}")
    print(f"🎨 匹配颜色数: {len(result['colors'])}")
    print(f"📊 豆子总数: {result['total_beads']}")
    print("\n📋 颜色用量统计 (Top 3):")
    for cid, info in result['colors'][:3]:
        print(f"   {cid} {info['name']}: {info['count']}颗")
        
except Exception as e:
    print(f"❌ 验证失败: {e}")
    import traceback
    traceback.print_exc()