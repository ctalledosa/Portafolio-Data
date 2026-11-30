# Uso: coloca este script, bloques_para_pegar.html y tu portafolio.html en la misma carpeta y ejecuta:
#   python integrar_portafolio.py portafolio.html
# Genera portafolio_final.html con todo integrado.
import re, sys
src = sys.argv[1] if len(sys.argv) > 1 else 'portafolio.html'
html = open(src, encoding='utf-8').read()
b = open('bloques_para_pegar.html', encoding='utf-8').read()
foto  = b.split('<!-- ===== FOTO ===== -->')[1].split('<!-- ===== CSS ===== -->')[0].strip()
css   = b.split('<!-- ===== CSS ===== -->')[1].split('<!-- ===== CASOS')[0]
css   = re.sub(r'</?style>', '', css).strip()
casos = b.split('<!-- ===== CASOS (al inicio) ===== -->')[1].split('<!-- ===== ARTICULOS ===== -->')[0].strip()
arts  = b.split('<!-- ===== ARTICULOS ===== -->')[1].strip()
html, n1 = re.subn(r'<img class="avatar".*?>', lambda m: foto, html, count=1, flags=re.S)
html = html.replace('</style>', css + '\n  </style>', 1)
html = html.replace('<div class="cases-grid">', '<div class="cases-grid">\n' + casos + '\n', 1)
html = html.replace('</main>', arts + '\n  </main>', 1)
html = html.replace('1IrRN5DTtEOmnsuNIqSf6K_c4AsAXhDCV/preview', '1HNpimAQTFya-H3f53m1p-xyiWnTu60Fv/preview')
open('portafolio_final.html', 'w', encoding='utf-8').write(html)
print('Listo: portafolio_final.html | foto reemplazada:', n1 == 1)
