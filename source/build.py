from pathlib import Path
import json,re
root=Path(__file__).resolve().parent.parent
template=(root/'source/world.template.html').read_text(encoding='utf-8')
themes=json.loads((root/'source/themes.json').read_text(encoding='utf-8'))
for name,file in [('normal','normal.html'),('christmas','index.html')]:
    out=template
    for key,value in themes[name].items():
        out=out.replace('@@'+key+'@@',value)
    if re.search(r'@@[A-Z_]+@@',out): raise ValueError('Unresolved theme tokens: '+name)
    (root/file).write_text(out,encoding='utf-8',newline='\n')
    print(file)
