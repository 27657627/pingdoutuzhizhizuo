# 🛠️ Vercel 404 问题排查指南
## 问题：访问首页直接显示 `404: NOT_FOUND`
### ✅ 第一步：检查文件路径
**必须严格按照这个结构放文件：**
```
你的仓库根目录/
├── api/
│   ├── process.py  ← 必须在这里
│   └── colors.py   ← 必须在这里
├── index.html      ← 必须在根目录
├── requirements.txt ← 必须在根目录
└── vercel.json     ← 必须在根目录
```
❌ **常见错误：**
- `api` 拼写成 `API` 或 `Api`（Linux 区分大小写）
- index.html 放在 templates 文件夹里
- vercel.json 放错位置
### ✅ 第二步：更新 vercel.json
把老的 vercel.json 删除，替换成**更新后的配置：**
```json
{
  "version": 2,
  "builds": [
    {
      "src": "api/*.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "handle": "filesystem"
    },
    {
      "src": "/api/(.*)",
      "dest": "/api/$1"
    },
    {
      "src": "/.*",
      "dest": "/index.html"
    }
  ]
}
```
### ✅ 第三步：检查 Vercel 构建日志
1. 打开 Vercel → 你的项目 → **Deployments**
2. 找到最近一次失败的部署，点击进去
3. 点击 **View build log** 展开日志
4. 看看有没有报错信息
**常见报错：**
- ❌ `No handler function exported` → 检查 `api/process.py` 最后是否有 `def handler(request):`
- ❌ `ModuleNotFoundError: No module named 'PIL'` → 检查根目录是否有 `requirements.txt`，并且里面有 `Pillow>=9.0.0`
- ❌ `Build failed` → 看错误信息，一般是依赖安装问题，Vercel 会自动安装 requirements.txt
### ✅ 第四步：重新部署
修改完文件后，执行：
```bash
git add .
git commit -m "修复 404 路由问题"
git push
```
Vercel 会自动重新部署，等待 1-2 分钟再刷新访问。
### ✅ 第五步：检查默认分支名
如果你的 GitHub 默认分支叫 `master` 不是 `main`：
1. 在 Vercel 项目页面 → **Settings** → **Git**
2. 修改 Production Branch 为你的分支名
3. Redeploy
## 问题：页面能打开，但是生成时显示网络错误
✅ 检查浏览器控制台（F12 → Console）看看具体错误：
- 如果是 **CORS** 错误：不用管，代码已经加了 CORS 头，重新部署即可
- 如果是 **500** 错误：查看 Vercel Function 日志（项目 → Functions → process → Logs）
- 如果是 **413 Request Entity Too Large**：图片太大，Vercel 最大限制 10MB，压缩图片再试
## 快速修复命令（如果你本地有代码）
复制粘贴以下命令直接推送修复：
```bash
git pull
# 上面已经帮你修正了 vercel.json，直接推送即可
git add vercel.json
git commit -m "fix: 修复 404 路由问题"
git push
```
然后去 Vercel 等部署完成，重新打开就好了！
## 还是不行？终极检查清单
- [ ] 确保 `index.html` 能在 GitHub 页面根目录看到
- [ ] 确保 `api` 目录存在，并且里面有两个 `.py` 文件
- [ ] 确保文件名正确（都是小写）
- [ ] 确保 `requirements.txt` 在根目录
- [ ] 提交代码后，Vercel 显示 "Deployment Complete" 才能访问
如果还是 404，把 Vercel 构建日志截图给我，我再帮您看！👍