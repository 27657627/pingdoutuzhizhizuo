# 🚀 Vercel 部署完整教程
## 📦 项目文件结构（Vercel 专用版）
```
├── api/
│   ├── process.py    # 图片处理 API
│   └── colors.py     # 色卡 API
├── index.html         # 前端页面
├── requirements.txt   # Python 依赖
└── vercel.json        # Vercel 配置
```
---
## ✨ 为什么选择 Vercel？
- ✅ **完全免费**：个人版每月 100GB 带宽，足够小项目使用
- ✅ **自动 HTTPS**：自带 SSL 证书
- ✅ **全球 CDN**：访问速度快
- ✅ **一键部署**：连接 GitHub 自动部署
- ✅ **无需运维**：不用管服务器
---
## 🎯 部署步骤
### 第一步：准备 GitHub 账号
1. 如果没有 GitHub 账号，先注册：https://github.com/signup
2. 登录 GitHub
### 第二步：创建新仓库
1. 点击右上角 **+** → **New repository**
2. 仓库名填写：`perler-pattern-generator`（或你喜欢的名字）
3. 选择 **Public**（公开）
4. 勾选 **Add a README file**
5. 点击 **Create repository**
### 第三步：上传代码到 GitHub
#### 方法 A：使用 Git 命令行（推荐）
```bash
# 克隆你的仓库
git clone https://github.com/你的用户名/perler-pattern-generator.git
cd perler-pattern-generator
# 把所有文件复制进去
# 确保包含：api/, index.html, requirements.txt, vercel.json
# 提交代码
git add .
git commit -m "Initial commit: 拼豆图纸生成器"
git push origin main
```
#### 方法 B：网页上传（简单）
1. 进入你的 GitHub 仓库页面
2. 点击 **Add file** → **Upload files**
3. 把以下文件拖进去：
   - `api/process.py`
   - `api/colors.py`
   - `index.html`
   - `requirements.txt`
   - `vercel.json`
4. 填写提交信息，点击 **Commit changes**
### 第四步：连接 Vercel
1. 访问 Vercel 官网：https://vercel.com
2. 点击 **Sign Up**，选择 **Continue with GitHub**
3. 授权 Vercel 访问你的 GitHub
### 第五步：导入项目
1. 登录后点击 **Add New...** → **Project**
2. 在 **Import Git Repository** 页面找到你的仓库
3. 点击 **Import**
### 第六步：配置和部署
1. **Framework Preset**: 选择 `Other`
2. **Root Directory**: 保持 `./`
3. **Build Command**: 留空（不需要）
4. **Output Directory**: 留空
5. 点击 **Deploy**
### 第七步：等待部署完成
- Vercel 会自动构建，大约 1-2 分钟
- 看到 **✅ Ready** 表示成功
- 点击 **Visit** 打开你的网站
### 第八步：绑定自定义域名（可选）
1. 在项目页面点击 **Settings** → **Domains**
2. 输入你的域名
3. 按提示配置 DNS 记录
---
## 🔧 常见问题
### Q1: 部署失败怎么办？
查看 **Activity** 标签页的日志，常见原因：
- `requirements.txt` 格式错误
- Python 代码有语法错误
- 文件路径不对
### Q2: API 调用报错 404？
检查 `vercel.json` 的路由配置是否正确，确保：
- `api/` 目录存在
- 每个 `.py` 文件都有 `handler` 函数
### Q3: 图片上传失败？
Vercel Serverless 函数有 **10MB 载荷限制**，建议：
- 压缩图片后再上传
- 或在上传前用 Canvas 缩小图片尺寸
### Q4: 如何更新代码？
```bash
# 修改代码后
git add .
git commit -m "Update: 修复 xxx 问题"
git push
# Vercel 会自动重新部署
```
### Q5: 免费额度够用吗？
个人版免费额度：
- ⏱️ 每月 100GB 小时（运行时长）
- 🌐 每月 100GB 带宽
- 📁 每次请求最大 10MB
对于小型拼豆生成器完全够用！
---
## 🎉 部署成功后的效果
访问你的 Vercel 域名（如：`https://perler-pattern-generator.vercel.app`）
你将看到：
1. 🎨 精美的上传界面
2. 📐 可调节的网格大小滑块
3. 🖼️ 实时 Canvas 渲染的拼豆图纸
4. 📊 完整的颜色统计卡片
5. 📥 PNG 和 CSV 导出按钮
---
## 💡 优化建议
1. **添加图片压缩**：在前端用 Canvas 压缩大图
2. **增加进度条**：大图片处理时显示进度
3. **支持更多色卡**：扩展 `BEAD_COLORS` 数组
4. **添加分享功能**：生成图纸后可分享到社交媒体
---
## 📞 需要帮助？
- Vercel 官方文档：https://vercel.com/docs
- Serverless Functions: https://vercel.com/docs/functions
**祝部署顺利！** 🎊