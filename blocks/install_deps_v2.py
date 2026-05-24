import subprocess
import sys
# 使用uv pip安装Flask
result = subprocess.run(['uv', 'pip', 'install', 'flask', 'pillow', 'numpy'], capture_output=True, text=True)
if result.returncode == 0:
    print("✅ 依赖安装完成")
else:
    print("⚠️ uv安装失败，尝试直接导入...")
    # 检查是否已安装
    try:
        import flask
        import PIL
        import numpy
        print("✅ 依赖已存在，可直接使用")
    except ImportError as e:
        print(f"❌ 缺少依赖: {e}")