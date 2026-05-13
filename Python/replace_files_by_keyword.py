import shutil
from pathlib import Path

source_dir = Path(r'D:\repo\sf\Files1')
target_dir = Path(r'D:\repo\sf\Files2')
keyword = 'SALES'

# .rglob searches recursively; the f-string handles the keyword in the name
for file_path in source_dir.rglob(f'*{keyword}*'):
    if file_path.is_file():
        # Determine the relative path to maintain subfolder structure
        rel_path = file_path.relative_to(source_dir)
        target_path = target_dir / rel_path
        
        # Create necessary subfolders and copy (overwrites by default)
        target_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(file_path, target_path)
        print(f"Copied: {rel_path}")