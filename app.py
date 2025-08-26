#!/usr/bin/env python3
from flask import Flask, request, jsonify, send_from_directory, render_template_string
import subprocess
import os
import uuid
import time
from pathlib import Path

app = Flask(__name__)

# Create uploads directory
UPLOAD_DIR = Path("generated_diagrams")
UPLOAD_DIR.mkdir(exist_ok=True)

@app.route('/')
def index():
    with open('index.html', 'r') as f:
        return f.read()

@app.route('/generate', methods=['POST'])
def generate_diagram():
    try:
        data = request.get_json()
        prompt = data.get('prompt', '').strip()
        
        print(f"Received prompt: {prompt}")
        
        if not prompt:
            return jsonify({'success': False, 'error': 'Prompt is required'})
        
        # Generate unique filename
        unique_id = str(uuid.uuid4())[:8]
        timestamp = int(time.time())
        
        print(f"Running diagram generator...")
        
        # Run the complete diagram generator with uv to ensure dependencies
        result = subprocess.run([
            'uv', 'run', '--with', 'diagrams', 'python', 'complete_diagram_generator.py', prompt
        ], capture_output=True, text=True, cwd='.')
        
        print(f"Command output: {result.stdout}")
        print(f"Command error: {result.stderr}")
        print(f"Return code: {result.returncode}")
        
        if result.returncode != 0:
            return jsonify({
                'success': False, 
                'error': f'Generation failed: {result.stderr}'
            })
        
        # Find the generated file
        generated_files = list(Path('.').glob('*architecture.png'))
        print(f"Found generated files: {generated_files}")
        
        if not generated_files:
            # List all PNG files for debugging
            all_pngs = list(Path('.').glob('*.png'))
            print(f"All PNG files: {all_pngs}")
            return jsonify({
                'success': False, 
                'error': f'No diagram file was generated. Found PNGs: {all_pngs}'
            })
        
        # Get the most recent file
        latest_file = max(generated_files, key=os.path.getctime)
        print(f"Latest file: {latest_file}")
        
        # Move to uploads directory with unique name
        new_filename = f"{unique_id}_{timestamp}_{latest_file.name}"
        new_path = UPLOAD_DIR / new_filename
        print(f"Moving {latest_file} to {new_path}")
        latest_file.rename(new_path)
        
        # Generate draw.io template URL
        drawio_result = subprocess.run([
            'python3', 'working_drawio_integration.py', prompt
        ], capture_output=True, text=True, cwd='.')
        
        drawio_url = drawio_result.stdout.strip() if drawio_result.returncode == 0 else None
        print(f"Draw.io URL: {drawio_url}")
        
        return jsonify({
            'success': True,
            'image_url': f'/image/{new_filename}',
            'filename': new_filename,
            'drawio_url': drawio_url
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Server error: {str(e)}'
        })

@app.route('/image/<filename>')
def serve_image(filename):
    return send_from_directory(UPLOAD_DIR, filename)

@app.route('/health')
def health():
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    print("🚀 AWS Architecture Diagram Generator Server")
    print("📍 Open: http://localhost:3000")
    print("🎨 Ready to generate beautiful diagrams!")
    app.run(debug=True, host='0.0.0.0', port=3000)