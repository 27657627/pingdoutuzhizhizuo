# 🔍 网络错误诊断指南
## 问题：点击生成图片时显示“网络错误”
### ✅ 第一步：浏览器控制台检查
1. 打开您的拼豆生成器页面
2. 按 **F12** 打开开发者工具
3. 点击 **Console**（控制台）标签
4. 点击“生成拼豆图纸”按钮
5. 观察控制台输出的红色错误信息
### ✅ 第二步：常见错误类型
#### 1. CORS 错误（跨域问题）
**错误信息示例：**
```
Access to fetch at 'https://your-domain.vercel.app/api/process' from origin 'https://your-domain.vercel.app' has been blocked by CORS policy
```
**解决方案：**
在 `api/process.py` 中确保设置了正确的 CORS 头：
```python
headers = {
    'Access-Control-Allow-Origin': '*',
    'Access-Control-Allow-Methods': 'POST, OPTIONS',
    'Access-Control-Allow-Headers': 'Content-Type',
    'Content-Type': 'application/json'
}
```
#### 2. 413 错误（文件太大）
**错误信息示例：**
```
413 Request Entity Too Large
```
**解决方案：**
Vercel 限制每个请求最大 **10MB**。在前端压缩图片：
```javascript
function compressImage(file) {
    const canvas = document.createElement('canvas');
    const ctx = canvas.getContext('2d');
    const img = new Image();
    img.onload = function() {
        canvas.width = Math.min(img.width, 800);
        canvas.height = Math.min(img.height, 800);
        ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
        canvas.toBlob(function(blob) {
            // 使用压缩后的 blob
        }, 'image/jpeg', 0.8);
    };
    img.src = URL.createObjectURL(file);
}
```
#### 3. 500 错误（服务器内部错误）
**错误信息示例：**
```
500 Internal Server Error
```
**解决方案：**
查看 Vercel Function 日志：
1. Vercel 项目 → Functions → `api/process` → Logs
2. 看错误信息，常见原因：
   - PIL 库未正确安装
   - Python 代码语法错误
   - 内存不足
#### 4. 404 错误（API 找不到）
**错误信息示例：**
```
404 Not Found
```
**解决方案：**
确保 `vercel.json` 路由配置正确，并且 `api/` 目录存在。
### ✅ 第三步：快速修复脚本
如果控制台显示具体错误，我可以为您写针对性修复代码。
#### 示例：修复 CORS 问题
```python
# 在 api/process.py 的 handler 函数开头添加：
def handler(request):
    headers = {
        'Access-Control-Allow-Origin': '*',
        'Access-Control-Allow-Methods': 'POST, OPTIONS',
        'Access-Control-Allow-Headers': 'Content-Type, Authorization',
        'Access-Control-Max-Age': '86400',
        'Content-Type': 'application/json'
    }
    
    if request.method == 'OPTIONS':
        return {
            'statusCode': 200,
            'headers': headers,
            'body': ''
        }
```
#### 示例：修复图片大小限制
```javascript
// 在前端 index.html 的 handleFile 函数中添加压缩逻辑
function handleFile(file) {
    if (file.size > 5 * 1024 * 1024) { // 超过5MB
        compressImage(file); // 调用压缩函数
    } else {
        // 正常处理
    }
}
```
### ✅ 第四步：Vercel 日志查看
1. 登录 Vercel → 您的项目
2. 点击 **Deployments** → 最新部署
3. 点击 **Functions** → `api/process`
4. 查看 **Logs**，里面有详细错误信息
### ✅ 第五步：提供错误截图
如果以上步骤无法解决，请提供：
1. 浏览器控制台错误截图
2. Vercel Function 日志截图
我就能为您写精准修复代码！