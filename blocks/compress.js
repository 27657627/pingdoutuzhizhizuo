/**
 * 前端图片压缩函数
 * 解决 Vercel 10MB 限制问题
 */
function compressImage(file, maxWidth = 800, maxHeight = 800, quality = 0.8) {
    return new Promise((resolve, reject) => {
        const reader = new FileReader();
        reader.onload = function(e) {
            const img = new Image();
            img.onload = function() {
                const canvas = document.createElement('canvas');
                const ctx = canvas.getContext('2d');
                
                // 计算缩放比例
                let width = img.width;
                let height = img.height;
                
                if (width > maxWidth || height > maxHeight) {
                    const ratio = Math.min(maxWidth / width, maxHeight / height);
                    width = Math.floor(width * ratio);
                    height = Math.floor(height * ratio);
                }
                
                canvas.width = width;
                canvas.height = height;
                
                ctx.drawImage(img, 0, 0, width, height);
                
                canvas.toBlob(function(blob) {
                    const compressedFile = new File([blob], file.name, {
                        type: 'image/jpeg',
                        lastModified: Date.now()
                    });
                    resolve(compressedFile);
                }, 'image/jpeg', quality);
            };
            img.src = e.target.result;
        };
        reader.readAsDataURL(file);
    });
}
// 使用示例：
async function handleFile(file) {
    if (!file.type.startsWith('image/')) {
        showToast('请上传图片文件');
        return;
    }
    
    // 如果文件大于5MB，压缩
    if (file.size > 5 * 1024 * 1024) {
        console.log('图片过大，开始压缩...');
        try {
            file = await compressImage(file);
            console.log('压缩完成，新大小:', file.size);
        } catch (err) {
            console.error('压缩失败:', err);
        }
    }
    
    uploadedFile = file;
    const reader = new FileReader();
    reader.onload = (e) => {
        previewImg.src = e.target.result;
        previewImg.style.display = 'block';
        generateBtn.disabled = false;
        showToast('图片已加载，点击生成图纸');
    };
    reader.readAsDataURL(file);
}