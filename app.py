from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def mix_texts(text1, text2, add_blank_line=True):
    """二つのテキストを行ごとに交互にミックスする"""
    lines1 = text1.strip().split('\n')
    lines2 = text2.strip().split('\n')
    
    mixed_lines = []
    max_len = max(len(lines1), len(lines2))
    
    for i in range(max_len):
        if i < len(lines1):
            mixed_lines.append(lines1[i])
        
        if i < len(lines2):
            mixed_lines.append(lines2[i])
        
        if add_blank_line and i < max_len - 1:
            mixed_lines.append('')
    
    return '\n'.join(mixed_lines)

def split_mixed_text(mixed_text, has_blank_lines=True):
    """ミックスされたテキストを2つに分割する"""
    lines = mixed_text.strip().split('\n')
    text1_lines = []
    text2_lines = []
    
    if has_blank_lines:
        filtered_lines = [line for line in lines if line.strip() != '']
        for i, line in enumerate(filtered_lines):
            if i % 2 == 0:
                text1_lines.append(line)
            else:
                text2_lines.append(line)
    else:
        for i, line in enumerate(lines):
            if i % 2 == 0:
                text1_lines.append(line)
            else:
                text2_lines.append(line)
    
    return '\n'.join(text1_lines), '\n'.join(text2_lines)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/mix', methods=['POST'])
def mix():
    try:
        data = request.json
        text1 = data.get('text1', '')
        text2 = data.get('text2', '')
        add_blank_line = data.get('addBlankLine', True)
        
        if not text1 or not text2:
            return jsonify({'error': 'テキストを両方入力してください'}), 400
        
        result = mix_texts(text1, text2, add_blank_line)
        return jsonify({'result': result})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/split', methods=['POST'])
def split():
    try:
        data = request.json
        mixed_text = data.get('mixedText', '')
        has_blank_lines = data.get('hasBlankLines', True)
        
        if not mixed_text:
            return jsonify({'error': 'テキストを入力してください'}), 400
        
        text1, text2 = split_mixed_text(mixed_text, has_blank_lines)
        return jsonify({'text1': text1, 'text2': text2})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)