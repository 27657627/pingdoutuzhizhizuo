# 在 app.py 的 @app.route('/api/process') 之前添加以下路由：
@app.route('/api/colors')
def get_colors():
    """返回标准拼豆色卡"""
    return jsonify(BEAD_COLORS)