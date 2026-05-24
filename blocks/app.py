"""
拼豆图纸生成器 - 完整Web应用
部署方式: python app.py 或 gunicorn app:app
"""
from flask import Flask, request, jsonify, render_template, send_file
from PIL import Image
import numpy as np
import io
import base64
import csv
import os
app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB限制
# 标准拼豆色卡 (Hama/Perler 兼容)
BEAD_COLORS = [
    {"id": "H01", "name": "白色", "rgb": (255, 255, 255)},
    {"id": "H02", "name": "黑色", "rgb": (0, 0, 0)},
    {"id": "H03", "name": "红色", "rgb": (220, 20, 20)},
    {"id": "H04", "name": "深红", "rgb": (160, 0, 0)},
    {"id": "H05", "name": "橙色", "rgb": (255, 140, 0)},
    {"id": "H06", "name": "黄色", "rgb": (255, 220, 0)},
    {"id": "H07", "name": "浅黄", "rgb": (255, 255, 150)},
    {"id": "H08", "name": "绿色", "rgb": (0, 180, 60)},
    {"id": "H09", "name": "深绿", "rgb": (0, 100, 40)},
    {"id": "H10", "name": "浅绿", "rgb": (150, 220, 150)},
    {"id": "H11", "name": "蓝色", "rgb": (0, 80, 200)},
    {"id": "H12", "name": "深蓝", "rgb": (0, 0, 140)},
    {"id": "H13", "name": "浅蓝", "rgb": (100, 180, 255)},
    {"id": "H14", "name": "紫色", "rgb": (140, 0, 180)},
    {"id": "H15", "name": "浅紫", "rgb": (200, 150, 230)},
    {"id": "H16", "name": "粉色", "rgb": (255, 120, 180)},
    {"id": "H17", "name": "浅粉", "rgb": (255, 200, 220)},
    {"id": "H18", "name": "棕色", "rgb": (140, 80, 40)},
    {"id": "H19", "name": "浅棕", "rgb": (200, 150, 100)},
    {"id": "H20", "name": "米色", "rgb": (240, 220, 190)},
    {"id": "H21", "name": "灰色", "rgb": (150, 150, 150)},
    {"id": "H22", "name": "深灰", "rgb": (80, 80, 80)},
    {"id": "H23", "name": "浅灰", "rgb": (200, 200, 200)},
    {"id": "H24", "name": "肤色", "rgb": (255, 210, 180)},
    {"id": "H25", "name": "深肤", "rgb": (210, 160, 120)},
    {"id": "H26", "name": "青色", "rgb": (0, 200, 200)},
    {"id": "H27", "name": "薄荷绿", "rgb": (150, 255, 200)},
    {"id": "H28", "name": "薰衣草", "rgb": (180, 160, 220)},
    {"id": "H29", "name": "珊瑚红", "rgb": (255, 100, 100)},
    {"id": "H30", "name": "金色", "rgb": (220, 180, 50)},
    {"id": "H31", "name": "银色", "rgb": (190, 190, 200)},
    {"id": "H32", "name": "透明", "rgb": (245, 245, 250)},
    {"id": "H33", "name": "荧光黄", "rgb": (230, 255, 0)},
    {"id": "H34", "name": "荧光粉", "rgb": (255, 0, 150)},
    {"id": "H35", "name": "荧光绿", "rgb": (0, 255, 100)},
    {"id": "H36", "name": "荧光橙", "rgb": (255, 120, 0)},
    {"id": "H37", "name": "海军蓝", "rgb": (20, 40, 100)},
    {"id": "H38", "name": "橄榄绿", "rgb": (120, 140, 60)},
    {"id": "H39", "name": "砖红", "rgb": (180, 60, 40)},
    {"id": "H40", "name": "奶油白", "rgb": (255, 245, 230)},
]
def rgb_to_hex(rgb):
    return '#{:02x}{:02x}{:02x}'.format(*rgb)
def find_closest_color(target_rgb):
    """寻找最接近的拼豆颜色"""
    min_dist = float('inf')
    closest = BEAD_COLORS[0]
    for color in BEAD_COLORS:
        dist = sum((a - b) ** 2 for a, b in zip(target_rgb, color['rgb']))
        if dist < min_dist:
            min_dist = dist
            closest = color
    return closest
def process_image(image_bytes, grid_width, grid_height):
    """处理图片并生成拼豆图纸数据"""
    img = Image.open(io.BytesIO(image_bytes)).convert('RGB')
    
    # 保持比例缩放
    orig_w, orig_h = img.size
    ratio = min(grid_width / orig_w, grid_height / orig_h)
    new_w = int(orig_w * ratio)
    new_h = int(orig_h * ratio)
    img = img.resize((new_w, new_h), Image.LANCZOS)
    
    # 创建居中画布
    canvas = Image.new('RGB', (grid_width, grid_height), (255, 255, 255))
    offset_x = (grid_width - new_w) // 2
    offset_y = (grid_height - new_h) // 2
    canvas.paste(img, (offset_x, offset_y))
    
    # 转换为numpy数组
    arr = np.array(canvas)
    
    # 颜色量化
    grid = []
    color_counts = {}
    
    for y in range(grid_height):
        row = []
        for x in range(grid_width):
            pixel = tuple(arr[y, x])
            matched = find_closest_color(pixel)
            row.append(matched['id'])
            
            if matched['id'] not in color_counts:
                color_counts[matched['id']] = {
                    'name': matched['name'],
                    'rgb': matched['rgb'],
                    'count': 0
                }
            color_counts[matched['id']]['count'] += 1
        grid.append(row)
    
    # 按数量排序
    sorted_colors = sorted(color_counts.items(), key=lambda x: x[1]['count'], reverse=True)
    
    return {
        'grid': grid,
        'colors': sorted_colors,
        'total_beads': grid_width * grid_height,
        'width': grid_width,
        'height': grid_height
    }
@app.route('/')
def index():
    return render_template('index.html')
@app.route('/api/colors')
def get_colors():
    """返回标准拼豆色卡"""
    return jsonify(BEAD_COLORS)

@app.route('/api/process', methods=['POST'])
def process():
    if 'image' not in request.files:
        return jsonify({'error': '未上传图片'}), 400
    
    file = request.files['image']
    if file.filename == '':
        return jsonify({'error': '未选择文件'}), 400
    
    try:
        grid_width = int(request.form.get('width', 50))
        grid_height = int(request.form.get('height', 50))
        
        # 限制最大尺寸
        grid_width = min(max(grid_width, 10), 150)
        grid_height = min(max(grid_height, 10), 150)
        
        image_bytes = file.read()
        result = process_image(image_bytes, grid_width, grid_height)
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500
@app.route('/api/export/png')
def export_png():
    """导出拼豆图纸PNG"""
    try:
        grid_data = request.args.get('grid')
        import json
        grid = json.loads(grid_data)
        width = len(grid[0])
        height = len(grid)
        
        cell_size = 20
        img = Image.new('RGB', (width * cell_size, height * cell_size), (255, 255, 255))
        
        color_map = {c['id']: c['rgb'] for c in BEAD_COLORS}
        
        for y in range(height):
            for x in range(width):
                color_id = grid[y][x]
                rgb = color_map.get(color_id, (255, 255, 255))
                for dy in range(cell_size):
                    for dx in range(cell_size):
                        img.putpixel((x * cell_size + dx, y * cell_size + dy), rgb)
        
        buf = io.BytesIO()
        img.save(buf, format='PNG')
        buf.seek(0)
        return send_file(buf, mimetype='image/png', as_attachment=True, download_name='perler_pattern.png')
    except Exception as e:
        return jsonify({'error': str(e)}), 500
@app.route('/api/export/csv')
def export_csv():
    """导出颜色统计CSV"""
    try:
        colors_data = request.args.get('colors')
        import json
        colors = json.loads(colors_data)
        
        buf = io.StringIO()
        writer = csv.writer(buf)
        writer.writerow(['颜色编号', '颜色名称', 'RGB', '数量', '占比(%)'])
        
        total = sum(c['count'] for _, c in colors)
        for color_id, info in colors:
            rgb_str = f"RGB({info['rgb'][0]},{info['rgb'][1]},{info['rgb'][2]})"
            pct = round(info['count'] / total * 100, 1) if total > 0 else 0
            writer.writerow([color_id, info['name'], rgb_str, info['count'], pct])
        
        buf.seek(0)
        return send_file(
            io.BytesIO(buf.getvalue().encode('utf-8-sig')),
            mimetype='text/csv',
            as_attachment=True,
            download_name='color_stats.csv'
        )
    except Exception as e:
        return jsonify({'error': str(e)}), 500
if __name__ == '__main__':
    os.makedirs('templates', exist_ok=True)
    print("🚀 拼豆图纸生成器已启动!")
    print("🌐 访问地址: http://localhost:5000")
    app.run(host='0.0.0.0', port=5000, debug=True)