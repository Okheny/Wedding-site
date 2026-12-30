from pathlib import Path
import json

root = Path('images/bridal-party')
result = {}

for group in ('groomsmen', 'bridesmaids'):
    folder = root / group
    result[group] = [
        {
            'name': p.stem.replace('_', ' ').replace('-', ' ').title(),
            'photo': p.as_posix()
        }
        for p in sorted(folder.iterdir())
        if p.is_file() and p.suffix.lower() in ('.jpg', '.jpeg', '.png', '.webp')
    ] if folder.exists() else []

(root / 'photos.json').parent.mkdir(parents=True, exist_ok=True)
(root / 'photos.json').write_text(json.dumps(result, indent=2) + '\n')
