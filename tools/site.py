"""自分のサイトに置く版を作る。使い方: python3 tools/site.py https://名前.github.io/リポジトリ/ docs
index.html のリンクを差し替え、SNSのカード用の情報を足して、thumb.jpg と一緒に書き出す。"""
import pathlib,re,sys
url=sys.argv[1].rstrip('/')+'/';out=pathlib.Path(sys.argv[2]);root=pathlib.Path(__file__).resolve().parent.parent
s=(root/'index.html').read_text(encoding='utf-8')
s,n=re.subn(r"const LINK='[^']*'","const LINK=location.origin+location.pathname",s);assert n==1
d='飛んで、走って、撃って、壊せ。ブラウザで遊べる3Dゲーム。非公式のファン作品です。'
tags=f'''<meta name="description" content="{d}">
<meta property="og:type" content="website"><meta property="og:title" content="GoGo!Anthropic!!"><meta property="og:description" content="{d}"><meta property="og:url" content="{url}"><meta property="og:image" content="{url}thumb.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">'''
s,n=re.subn(r'<link rel="artifact-thumbnail"[^>]*>\n<meta name="claude:search"[^>]*>',lambda m:tags,s);assert n==1
out.mkdir(parents=True,exist_ok=True);(out/'index.html').write_text(s,encoding='utf-8');(out/'thumb.jpg').write_bytes((root/'thumb.jpg').read_bytes())
(out/'.nojekyll').write_text('')
print(url,'claude.ai' in s)
