#!/usr/bin/env python3
"""Verificações técnicas. Não avaliam qualidade visual. Imagens requerem ImageMagick."""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from projeto import slug  # noqa: E402  (mesma regra de nomes na criação e na conferência)

CFG = json.loads((Path(__file__).resolve().parent / "formatos.json").read_text(encoding="utf-8"))
NOME = re.compile(r"^([a-z0-9-]+)_([a-z0-9-]+)_([a-z0-9-]+)(_[a-z0-9-]+)?_v\d{2,}\.(png|jpg|jpeg)$")


def magick(*args):
    if not shutil.which("magick"):
        sys.exit("ERRO: ImageMagick (magick) não encontrado")
    r = subprocess.run(["magick", *map(str, args)], capture_output=True, text=True)
    if r.returncode:
        sys.exit("ERRO magick: " + r.stderr.strip())
    return r.stdout


def info(arquivo):
    largura, altura, cor, formato = magick("identify", "-format", "%w|%h|%[colorspace]|%m\n", str(arquivo) + "[0]").split("\n")[0].split("|")
    return int(largura), int(altura), cor, formato


def cmd_pecas(a):
    base = Path(a.pasta)
    erros, avisos, chaves = [], [], {"feed": set(), "stories": set()}
    contagem, total, conferidas = {"feed": 0, "stories": 0}, 0, 0
    tamanhos = {}
    for item in a.tamanho or []:
        m = re.fullmatch(r"([a-z0-9-]+)=(\d+)x(\d+)", item)
        if not m or m.group(1) in CFG["formatos"]:
            sys.exit("ERRO: use --tamanho formato=LxA para formato fora de feed/stories: " + item)
        tamanhos[m.group(1)] = (int(m.group(2)), int(m.group(3)))
    # percorre tudo: arquivo na raiz ou em outra subpasta não pode passar sem conferência
    for f in sorted(base.rglob("*")) if base.is_dir() else []:
        partes = f.relative_to(base).parts
        if any(x.startswith(".") for x in partes):
            continue
        if f.is_dir():
            if f.is_symlink():
                erros.append("/".join(partes) + ": pasta por link simbólico não é percorrida; copie os arquivos")
            continue
        social = partes[0] if len(partes) == 2 and partes[0] in CFG["formatos"] else None
        total += 1
        rel = "/".join(partes)
        if f.suffix.lower() in (".gif", ".webp", ".tif", ".tiff", ".bmp", ".avif", ".heic", ".svg"):
            erros.append(rel + ": formato de imagem não conferido; exporte em PNG ou JPG")
            continue
        if f.suffix.lower() not in (".png", ".jpg", ".jpeg"):
            avisos.append(rel + ": não é PNG/JPG, não verificado")
            continue
        if social:
            contagem[social] += 1
        m = NOME.match(f.name)
        token = m.group(3) if m else None
        if not m or (social and token != social):
            erros.append("%s: nome fora do padrão cliente_campanha_%s[_variacao]_vNN" % (rel, social or "formato"))
        else:
            campanha = base.resolve().parent
            if base.resolve().name == "06-exportacoes" and (m.group(1), m.group(2)) != (slug(campanha.parent.name), slug(campanha.name)):
                erros.append(rel + ": cliente/campanha do nome diferem da pasta")
            if social:
                chaves[social].add((m.group(1), m.group(2), m.group(4) or ""))
        w, h, cor, tipo = info(f)
        conferidas += 1
        esperado = None
        if social:
            spec = CFG["formatos"][social]
            esperado = (spec["largura"], spec["altura"])
        elif token in CFG["formatos"]:
            erros.append("%s: peça %s deve ficar em %s/" % (rel, token, token))
        elif token:
            medida = re.fullmatch(r"(\d+)x(\d+)", token)
            esperado = tamanhos.get(token) or (medida and (int(medida.group(1)), int(medida.group(2))))
            if not esperado:
                erros.append("%s: %dx%d sem medida de referência; informe --tamanho %s=LxA" % (rel, w, h, token))
        if esperado and (w, h) != tuple(esperado):
            erros.append("%s: %dx%d, esperado %dx%d" % (rel, w, h, esperado[0], esperado[1]))
        if cor.lower() not in ("srgb", "gray"):
            erros.append("%s: espaço de cor %s (exportar em sRGB)" % (rel, cor))
        if (tipo == "PNG") != (f.suffix.lower() == ".png"):
            erros.append("%s: extensão não corresponde ao conteúdo (%s)" % (rel, tipo))
        if f.stat().st_size > 30 * 1024 * 1024:
            erros.append(rel + ": acima de 30 MB")
    if not total:
        erros.append("nenhuma peça em %s" % base)
    elif not conferidas:
        erros.append("nenhuma imagem PNG/JPG conferida em %s" % base)
    elif a.apenas and not contagem[a.apenas]:
        erros.append("nenhuma peça em %s/%s" % (base, a.apenas))
    elif not a.apenas:
        # carrossel (variação cNN) vale só no feed
        for fmt, outro in (("feed", "stories"), ("stories", "feed")):
            for c in sorted(chaves[fmt] - chaves[outro]):
                # stories de divulgação de um carrossel não tem par no feed
                divulga = fmt == "stories" and any(x[:2] == c[:2] and re.fullmatch(r"_c\d+", x[2]) for x in chaves["feed"])
                if not re.fullmatch(r"_c\d+", c[2]) and not divulga:
                    erros.append("%s sem par em %s: %s_%s%s" % (fmt, outro, c[0], c[1], c[2]))
    for x in avisos:
        print("AVISO " + x)
    for x in erros:
        print("ERRO " + x)
    print("%d arquivo(s), %d erro(s). Verificação técnica apenas: a inspeção visual continua obrigatória." % (total, len(erros)))
    sys.exit(1 if erros else 0)


def cmd_previa(a):
    img, saida = Path(a.imagem), Path(a.saida)
    if not img.is_file():
        sys.exit("ERRO: imagem não encontrada: %s" % img)
    saida.mkdir(parents=True, exist_ok=True)
    w, h, _, _ = info(img)
    mobile = saida / (img.stem + "_mobile.png")
    magick(img, "-resize", "390x", mobile)
    print(mobile)
    zona = a.zona
    if not zona:
        zona = next((s["zona"] for s in CFG["formatos"].values() if (s["largura"], s["altura"]) == (w, h)), None)
    if not zona:
        print("sem overlay: tamanho não padrão (use --zona se aplicável)")
        return
    if zona == "ads" and abs(h / w - 16 / 9) > 0.01:
        sys.exit("ERRO: zona ads vale só para 9:16; em 4:5 use a zona feed")
    z = CFG["zonas"][zona]
    top, base, lat = z["topo"], z["base"], z["laterais"]
    faixas = [(0, 0, w, top), (0, h - base, w, h), (0, top, lat, h - base), (w - lat, top, w, h - base)]
    desenho = ["-fill", "rgba(255,0,80,0.30)", "-stroke", "none"]
    for x0, y0, x1, y1 in faixas:
        desenho += ["-draw", "rectangle %d,%d %d,%d" % (x0, y0, x1 - 1, y1 - 1)]
    if (w, h) == (1080, 1350):  # recorte 3:4 da grade do perfil do Instagram
        corte = round((w - h * 3 / 4) / 2)
        desenho += ["-fill", "none", "-stroke", "cyan", "-strokewidth", "2",
                    "-draw", "rectangle %d,1 %d,%d" % (corte, w - corte, h - 2)]
    overlay = saida / ("%s_zonas-%s.png" % (img.stem, zona))
    magick(img, *desenho, overlay)
    print(overlay)


def luminancia(hexa):
    h = hexa.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", h):
        sys.exit("ERRO: cor inválida: " + hexa)
    canais = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    r, g, b = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in canais]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def cores_da_area(imagem, area):
    m = re.fullmatch(r"(\d+),(\d+),(\d+)x(\d+)", area or "")
    if not m:
        sys.exit("ERRO: use --area x,y,LxA (área do fundo ao lado do texto, sem letras)")
    x, y, w, h = map(int, m.groups())
    if not Path(imagem).is_file():
        sys.exit("ERRO: imagem não encontrada: %s" % imagem)
    iw, ih, _, _ = info(imagem)
    if not w or not h or x + w > iw or y + h > ih:
        sys.exit("ERRO: área fora da imagem %dx%d" % (iw, ih))
    # blocos de ~4 px: ignora grão isolado, mas preserva manchas, bordas e degradês
    grade = "%dx%d!" % (max(1, min(60, w // 4)), max(1, min(60, h // 4)))
    saida = magick(imagem, "-crop", "%dx%d+%d+%d" % (w, h, x, y), "+repage", "-colorspace", "sRGB", "-alpha", "on",
                   "-resize", grade, "-depth", "8", "txt:-")
    cores = re.findall(r"#([0-9A-Fa-f]{8})\b", saida)
    if not cores:
        sys.exit("ERRO: não foi possível ler os pixels da área")
    if any(int(c[6:], 16) < 250 for c in cores):
        sys.exit("ERRO: área com transparência; meça na peça final exportada")
    return ["#" + c[:6].upper() for c in cores]


def razao_entre(a, b):
    claro, escuro = sorted((luminancia(a), luminancia(b)), reverse=True)
    return (claro + 0.05) / (escuro + 0.05)


def cmd_contraste(a):
    if a.em:
        if a.cor2:
            sys.exit("ERRO: com --em informe só a cor do texto")
        fundos = cores_da_area(a.em, a.area)
        a.cor2 = min(fundos, key=lambda c: razao_entre(a.cor1, c))
        print("pior ponto do fundo: %s (de %d amostras)" % (a.cor2, len(fundos)))
    elif a.area:
        sys.exit("ERRO: --area só vale com --em")
    elif not a.cor2:
        sys.exit("ERRO: informe duas cores, ou uma cor com --em e --area")
    razao = razao_entre(a.cor1, a.cor2)
    nivel = "ok para qualquer texto" if razao >= 4.5 else "só título grande" if razao >= 3 else "insuficiente"
    print("%.2f:1 (%s)" % (razao, nivel))
    sys.exit(0 if razao >= 3 else 1)


def cmd_ambiente(_):
    for nome in ("magick", "node", "ffmpeg", "rsvg-convert", "fc-list"):
        print("%-13s %s" % (nome, shutil.which(nome) or "ausente"))
    apps = []
    for padrao in ("*Chrome.app", "Figma.app", "Figma/Figma.app", "Adobe Photoshop*/*.app", "Adobe Illustrator*/*.app"):
        apps += [p.name for p in Path("/Applications").glob(padrao)]
    print("apps: %s" % (", ".join(sorted(apps)) or "nenhum detectado"))
    print("Instalado não significa operável; MCPs/conectores devem ser verificados na sessão.")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("pecas", help="valida 06-exportacoes")
    s.add_argument("pasta")
    s.add_argument("--apenas", choices=["feed", "stories"], help="quando só um formato foi pedido")
    s.add_argument("--tamanho", action="append", metavar="FORMATO=LxA", help="medida de formato extra, ex.: banner=1920x1080 (repetível)")
    s.set_defaults(f=cmd_pecas)
    s = sub.add_parser("previa", help="miniatura mobile e overlay de zonas seguras")
    s.add_argument("imagem")
    s.add_argument("--saida", required=True)
    s.add_argument("--zona", choices=list(CFG["zonas"]))
    s.set_defaults(f=cmd_previa)
    s = sub.add_parser("contraste", help="razão WCAG entre duas cores HEX")
    s.add_argument("cor1")
    s.add_argument("cor2", nargs="?")
    s.add_argument("--em", help="imagem da peça, para medir o fundo nos pixels")
    s.add_argument("--area", help="x,y,LxA de fundo ao lado do texto")
    s.set_defaults(f=cmd_contraste)
    sub.add_parser("ambiente", help="ferramentas locais").set_defaults(f=cmd_ambiente)
    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
