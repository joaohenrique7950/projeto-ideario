#!/usr/bin/env python3
"""Gera o kit visual do Ideário: todas as mídias a partir do mesmo símbolo SVG."""
from pathlib import Path
from io import BytesIO
import shutil, json, zipfile
from PIL import Image, ImageDraw, ImageFont
import cairosvg

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "brand" / "ideario-brandkit-v1.0.0"
if OUT.exists(): shutil.rmtree(OUT)
OUT.mkdir(parents=True)
INK, JADE, MINT, PAPER, MUTED = "#152B30", "#147965", "#59C6AA", "#F7F8F4", "#B0C0BD"

def write(name, content):
    p=OUT/name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(content) if isinstance(content,bytes) else p.write_text(content,encoding="utf-8")
    return p

def mark(ink,accent):
    return (f'<circle cx="64" cy="27" r="8.5" fill="{ink}"/>'
     f'<path d="M64 49V91" fill="none" stroke="{ink}" stroke-width="16" stroke-linecap="round"/>'
     f'<path d="M56 62H38L27 51" fill="none" stroke="{ink}" stroke-width="8.5" stroke-linecap="round" stroke-linejoin="round"/>'
     f'<path d="M72 76H91L101 87" fill="none" stroke="{ink}" stroke-width="8.5" stroke-linecap="round" stroke-linejoin="round"/>'
     f'<circle cx="23" cy="47" r="9.5" fill="{accent}"/>'
     f'<circle cx="105" cy="90" r="9.5" fill="{accent}"/>')
def svg(body,w=128,h=128):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'
def png(name,source,w,h=None):
    write(name,cairosvg.svg2png(bytestring=source.encode(),output_width=w,output_height=h or w))
for name,ink,acc in [("primary",INK,JADE),("on-dark",PAPER,MINT),("black","#000000","#000000"),("white","#FFFFFF","#FFFFFF")]:
    write("logo/ideario-mark-"+name+".svg",svg(mark(ink,acc)))
write("logo/ideario-symbol.svg",svg(mark(INK,JADE)))
for name,ink,acc in [("light",INK,JADE),("dark",PAPER,MINT)]:
    lock=f'<g transform="translate(6 13) scale(1.2)">{mark(ink,acc)}</g><text x="175" y="108" fill="{ink}" font-family="Arial,sans-serif" font-size="86" font-weight="700">Ideário</text>'
    write("logo/ideario-lockup-"+name+".svg",svg(lock,700,160))
app=svg(f'<rect width="128" height="128" rx="26" fill="{INK}"/><g transform="translate(9 9) scale(.86)">{mark(PAPER,MINT)}</g>')
write("icons/app-icon.svg",app)
for n in (16,32,48,64,96,128,180,192,256,512,1024):
    png(("icons/favicon-" if n in (16,32,48) else "icons/app-")+str(n)+".png",app,n)
for n,name in [(180,"apple-touch-icon-180"),(192,"android-chrome-192"),(512,"android-chrome-512")]:
    png("icons/"+name+".png",app,n)
mask=svg(f'<rect width="128" height="128" fill="{INK}"/><g transform="translate(32 32) scale(.5)">{mark(PAPER,MINT)}</g>')
for n in (192,512): png("icons/maskable-"+str(n)+".png",mask,n)
png("icons/android-adaptive-background-432.png",svg(f'<rect width="128" height="128" fill="{INK}"/>'),432)
png("icons/android-adaptive-foreground-432.png",svg(f'<g transform="translate(34 34) scale(.47)">{mark(PAPER,MINT)}</g>'),432)
write("icons/android-adaptive-monochrome.svg",svg(f'<g transform="translate(34 34) scale(.47)">{mark("#000","#000")}</g>'))
ico=Image.open(BytesIO(cairosvg.svg2png(bytestring=app.encode(),output_width=64,output_height=64))).convert("RGBA")
ico.save(OUT/"icons/favicon.ico",format="ICO",sizes=[(16,16),(32,32),(48,48),(64,64)])
def font(size,bold=False):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p,size) if Path(p).exists() else ImageFont.load_default()
def banner(w,h,social=False):
    image=Image.new("RGB",(w,h),INK);draw=ImageDraw.Draw(image)
    size=int(h*(.42 if social else .52))
    logo=Image.open(BytesIO(cairosvg.svg2png(bytestring=svg(mark(PAPER,MINT)).encode(),output_width=size,output_height=size))).convert("RGBA")
    image.paste(logo,(int(w*.07),(h-size)//2),logo)
    x=int(w*(.335 if social else .305));draw.line([(x,int(h*.24)),(x,int(h*.76))],fill=JADE,width=3)
    tx=int(w*(.4 if social else .36))
    draw.text((tx,int(h*.26)),"Ideário",font=font(int(h*(.18 if social else .23)),True),fill=PAPER)
    draw.text((tx,int(h*(.56 if social else .59))),
     "Conecte. Explore. Desenvolva." if social else "Ideias em movimento, com contexto.",
     font=font(int(h*(.047 if social else .065))),fill=MUTED)
    if social:draw.text((tx,int(h*.73)),"PLUGIN DE IDEIAS / MVP BETA",font=font(int(h*.03)),fill=MINT)
    else:draw.line([(tx,int(h*.85)),(int(w*.63),int(h*.85))],fill=MINT,width=5)
    return image
for name,w,h,social in [("readme-hero.png",1600,480,False),("github-social-1280x640.png",1280,640,True),("social-1200x630.png",1200,630,True),("header-2400x720.png",2400,720,False)]:
    p=OUT/"banners"/name;p.parent.mkdir(parents=True,exist_ok=True);banner(w,h,social).save(p,optimize=True)
hero=(f'<rect width="1600" height="480" fill="{INK}"/>'
 f'<g transform="translate(128 116) scale(1.94)">{mark(PAPER,MINT)}</g>'
 f'<path d="M491 116V364" stroke="{JADE}" stroke-width="3"/>'
 f'<text x="570" y="250" fill="{PAPER}" font-family="Arial,sans-serif" font-size="116" font-weight="700">Ideário</text>'
 f'<text x="572" y="324" fill="{MUTED}" font-family="Arial,sans-serif" font-size="39">Ideias em movimento, com contexto.</text>'
 f'<path d="M572 389H1000" stroke="{MINT}" stroke-width="5"/>')
write("banners/readme-hero.svg",svg(hero,1600,480))
for name,col in [("black","#000000"),("white","#FFFFFF")]:
    write("print/one-ink-"+name+".svg",svg(mark(col,col)))
write("print/two-spot-colors.svg",svg(mark(INK,JADE)))
sticker=svg(f'<circle cx="100" cy="100" r="87" fill="none" stroke="#C02636" stroke-width="1.2" stroke-dasharray="4 4"/><circle cx="100" cy="100" r="79" fill="{PAPER}"/><g transform="translate(36 36)">{mark(INK,JADE)}</g>',200,200)
write("print/sticker-guide.svg",sticker);png("print/sticker-preview.png",sticker,800)
webmanifest={"name":"Ideário","short_name":"Ideário","start_url":"/","display":"standalone",
 "theme_color":INK,"background_color":PAPER,"icons":[{"src":f"../icons/{name}.png","sizes":f"{size}x{size}","type":"image/png","purpose":purpose} for name,size,purpose in [("android-chrome-192",192,"any"),("android-chrome-512",512,"any"),("maskable-192",192,"maskable"),("maskable-512",512,"maskable")]]}
write("pwa/site.webmanifest",json.dumps(webmanifest,ensure_ascii=False,indent=2)+"\n")
colors={"ink":INK,"jade":JADE,"mint":MINT,"paper":PAPER,"muted":MUTED}
write("tokens/design-tokens.json",json.dumps({"name":"Ideário","version":"1.0.0","colors":colors,"fontStack":"Inter,system-ui,sans-serif"},ensure_ascii=False,indent=2)+"\n")
write("tokens/brand.css",":root {\n"+"".join(f"  --ideario-{k}: {v};\n" for k,v in colors.items())+"}\n")
write("docs/MARCA.md",
 "# Marca Ideário 1.0.0\n\nSímbolo geométrico, duas conexões, sem gradientes, sombras ou ornamentos.\n\n"+
 "\n".join("- "+k+": "+v for k,v in colors.items())+
 "\n\nSímbolo em logo/; ícones em icons/; banners em banners/; tintas vetoriais em print/. Para produção física, consulte a gráfica quanto às tintas, separação, área de segurança e corte. Não há fontes redistribuídas.\n")
write("docs/USO-E-INTEGRACAO.md",
 "# Integração\n\nUse favicon.ico e favicon-16/32.png para web; Apple touch 180; PWA any e maskable 192/512; Android adaptive com layers background/foreground e monochrome.\n\nPara a imagem social do GitHub, enviar manualmente banners/github-social-1280x640.png em Settings → General → Social preview.\n\nPara silkagem: print/one-ink-black.svg ou white.svg; para duas tintas: print/two-spot-colors.svg. Confirmar especificações com a gráfica.\n")
write("LICENSE_ASSETS.md",
 "# Direitos da marca\n\nPacote criado para o Ideário. A publicação não concede licença geral de marca para exploração comercial independente. Nenhuma fonte redistribuída.\n")
write("README.md",
 "# Ideário — marca 1.0.0\n\nPacote com símbolos, logos, ícones, favicons, PWA, Android, banners, estampas e tokens, todos derivados da mesma geometria. Consulte docs/MARCA.md e docs/USO-E-INTEGRACAO.md.\n")
assets=ROOT/"assets";assets.mkdir(exist_ok=True)
for source,target in [
 ("logo/ideario-symbol.svg","ideario-mark.svg"),
 ("icons/app-512.png","ideario-logo-512.png"),
 ("icons/app-128.png","ideario-composer-128.png"),
 ("icons/favicon-16.png","favicon-16.png"),
 ("icons/favicon-32.png","favicon-32.png"),
 ("icons/favicon.ico","favicon.ico"),
 ("banners/readme-hero.svg","readme-hero.svg")]:
    shutil.copyfile(OUT/source,assets/target)
zip_path=ROOT/"brand"/"ideario-brandkit-v1.0.0.zip"
with zipfile.ZipFile(zip_path,"w",zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for f in sorted(p for p in OUT.rglob("*") if p.is_file()):
        z.write(f,f.relative_to(OUT))
with zipfile.ZipFile(zip_path) as z:
    assert z.testzip() is None
    assert len(z.namelist()) >= 40
print("Arquivos visuais gerados:",len(list(p for p in OUT.rglob("*") if p.is_file())))
