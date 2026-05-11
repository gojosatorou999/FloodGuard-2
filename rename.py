import os

replacements = {
    'FloodGuard': 'FloodGuard',
    'FloodGuard': 'FloodGuard',
    'floodguard': 'floodguard',
    'FloodGuard Assistant': 'FloodGuard Assistant',
    'FloodGuard': 'FloodGuard',
    'FLOODGUARD': 'FLOODGUARD'
}

def process_file(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except UnicodeDecodeError:
        return

    new_content = content
    for old, new in replacements.items():
        new_content = new_content.replace(old, new)
        
    if content != new_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {filepath}")

for root, dirs, files in os.walk('.'):
    if '.git' in root or 'node_modules' in root or '__pycache__' in root or 'venv' in root or 'env' in root:
        continue
    for file in files:
        if file.endswith(('.py', '.html', '.md', '.json', '.js', '.sh')):
            process_file(os.path.join(root, file))
