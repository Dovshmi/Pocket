from pathlib import Path
import re
root=Path(__file__).resolve().parent
html=(root.parent/'Pocket-Launch-v10.html').read_text(encoding='utf-8')
parts=[re.search(r'push\("([A-Za-z0-9+/=]+)"\)',p.read_text()).group(1) for p in sorted(root.glob('part-*.js'))]
html=re.sub(r'<script id="videoPayload" type="application/octet-stream"></script>.*?<script>document.getElementById\("videoPayload"\).textContent=window.pocketVideoParts.join\(""\);</script>',lambda _: '<script id="videoPayload" type="application/octet-stream">'+''.join(parts)+'</script>',html,flags=re.S)
(root.parent/'Pocket-Launch-v11-standalone.html').write_text(html,encoding='utf-8')
