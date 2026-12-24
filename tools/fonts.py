"""Makes src/www/head.woff and text.woff from a clone of https://github.com/google/fonts: python3 tools/fonts.py PATH/ofl

Sofia Sans and Sofia Sans Extra Condensed (OFL), only the letters that the app uses."""
from pathlib import Path
import sys
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
G=Path(sys.argv[1])
for src,dst,axis in (('sofiasans/SofiaSans[wght].ttf','text',(400,800)),('sofiasansextracondensed/SofiaSansExtraCondensed[wght].ttf','head',800)):
    o=subset.Options();o.layout_features=['kern','liga','mark','mkmk','ccmp','locl','lnum','pnum','tnum'];o.flavor='woff';o.hinting=False
    f=instancer.instantiateVariableFont(TTFont(G/src),{'wght':axis})
    s=subset.Subsetter(o);s.populate(unicodes=[*range(0x20,0x17f),*range(0x400,0x460),0x301,0x2010,0x2011,0x2013,0x2014,0x2018,0x2019,0x201a,0x201c,0x201d,0x201e,0x2026,0x20ac,0x2116,0x2190,0x2192,0x2212]);s.subset(f)
    out=Path('src/www/'+dst+'.woff');f.flavor='woff';f.save(out);print(out,out.stat().st_size//1024,'KB')
