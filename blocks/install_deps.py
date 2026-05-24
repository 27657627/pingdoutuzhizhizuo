import subprocess
import sys
# 安装Flask
subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'flask', 'pillow', 'numpy'])
print("✅ 依赖安装完成")