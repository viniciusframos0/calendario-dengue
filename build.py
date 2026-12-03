from pathlib import Path
s = Path("src")
html = (s / "index.src.html").read_text(encoding="utf-8")
for k, f in (("/*ENGINE*/", "engine.js"), ("/*DATA*/", "data.json"), ("/*APP*/", "app.js")):
    html = html.replace(k, (s / f).read_text(encoding="utf-8").replace("</script", "<\\/script"), 1)
Path("dist").mkdir(exist_ok=True)
Path("dist/calendario-dengue.html").write_text(html, encoding="utf-8")
print(len(html.encode()), "bytes (artifact)")

# Versão completa para o GitHub Pages: o artifact recebe o esqueleto na publicação; aqui ele vai no arquivo.
pagina = """<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Calendário da Dengue · ELECTRE III e IV</title>
<meta name="description" content="Em quais meses priorizar o combate à dengue? Calendário de ações para a gestão municipal com ELECTRE III e IV e dados do InfoDengue, para Belém ou qualquer cidade.">
<link rel="canonical" href="https://electredengue.com.br/">
<meta name="theme-color" content="#0b6e5f">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Calendário da Dengue">
<meta property="og:url" content="https://electredengue.com.br/">
<meta property="og:title" content="Em quais meses priorizar o combate à dengue?">
<meta property="og:description" content="Calendário de ações para a gestão municipal com ELECTRE III e IV e dados do InfoDengue: prevenção, assistência, atenção ao calor e rotina, mês a mês.">
<meta property="og:image" content="https://electredengue.com.br/og-image.png">
<meta property="og:image:secure_url" content="https://electredengue.com.br/og-image.png">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Calendário de janeiro a dezembro com as posturas de prevenção, assistência, transição, atenção ao calor e rotina para o combate à dengue.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Em quais meses priorizar o combate à dengue?">
<meta name="twitter:description" content="Calendário de ações com ELECTRE III e IV e dados do InfoDengue.">
<meta name="twitter:image" content="https://electredengue.com.br/og-image.png">
<script>try{var t=localStorage.getItem("tema");if(t==="light"||t==="dark")document.documentElement.setAttribute("data-theme",t)}catch(e){}</script>
<style>:root{color-scheme:light;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0;font:14px system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style>
</head>
<body>
""" + html.replace("<title>Calendário de Prioridade da Dengue</title>\n", "", 1) + """
</body>
</html>
"""
Path("index.html").write_text(pagina, encoding="utf-8")
print(len(pagina.encode()), "bytes (index.html)")
