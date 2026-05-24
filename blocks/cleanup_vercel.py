"""
清理 Vercel 部署中不再需要的文件
"""
import os
import shutil
# 删除 api 目录
api_dir = 'api'
if os.path.exists(api_dir):
    shutil.rmtree(api_dir)
    print(f"✅ 已删除 {api_dir} 目录")
else:
    print(f"ℹ️ {api_dir} 目录不存在")
# 删除 requirements.txt
req_file = 'requirements.txt'
if os.path.exists(req_file):
    os.remove(req_file)
    print(f"✅ 已删除 {req_file}")
else:
    print(f"ℹ️ {req_file} 不存在")
# 删除旧的 vercel 配置文件
old_files = ['VERCEL_DEPLOY.md', 'VERCEL_TROUBLESHOOTING.md', 'NETWORK_ERROR_DIAGNOSIS.md', 'compress.js']
for f in old_files:
    if os.path.exists(f):
        os.remove(f)
        print(f"✅ 已删除 {f}")
print("\n🎉 清理完成！现在您的项目结构应该是：")
print("""
├── index.html      ← 纯前端应用，所有功能在浏览器中完成
└── vercel.json     ← 静态部署配置
""")