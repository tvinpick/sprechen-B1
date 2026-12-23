from playwright.sync_api import sync_playwright
from pathlib import Path
import base64
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=str(Path('local/headless').absolute()),args=['--no-sandbox','--disable-gpu'])
 p=b.new_page()
 p.goto(Path('src/www/index.html').absolute().as_uri())
 for name,expr,w,h in [('town','landscape()',990,563),('max','avatar(0)',220,220),('tester','avatar(1)',220,220),('logo','logo',124,124)]:
  png=p.evaluate("""async() => {let svg="""+expr+""";let img=new Image();let cn=document.createElement('canvas');cn.width="""+str(w)+""";cn.height="""+str(h)+""";img.src='data:image/svg+xml;base64,'+btoa(unescape(encodeURIComponent(svg.replace('<svg','<svg xmlns="http://www.w3.org/2000/svg"').replace(/width="[^"]+"/,'width="'+cn.width+'"').replace(/height="[^"]+"/,'height="'+cn.height+'"'))));await img.decode();cn.getContext('2d').drawImage(img,0,0,cn.width,cn.height);return cn.toDataURL();}""")
  Path('src/www/'+name+'.png').write_bytes(base64.b64decode(png.split(',')[1]))
 b.close()
