#!/usr/bin/env python3
"""Biblioteca de clientes e projetos. Nunca sobrescreve nem apaga."""
import argparse
import datetime
import difflib
import json
import os
import re
import sys
import unicodedata
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
CONFIG = SKILL / "config.local.json"  # fora do Git
MARCA_DIRS = ["logos", "fontes", "elementos", "texturas", "fotos", "documentos", "referencias-aprovadas"]
CAMPANHA_DIRS = ["01-briefing", "02-referencias", "03-assets/originais", "04-editaveis",
                 "05-previas", "06-exportacoes/feed", "06-exportacoes/stories"]


def erro(msg):
    sys.exit("ERRO: " + msg)


def slug(texto):
    s = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    if not s:
        erro("nome vazio ou inválido: %r" % texto)
    return s


def config():
    if not CONFIG.exists():
        return {}
    try:
        return json.loads(CONFIG.read_text(encoding="utf-8"))
    except ValueError:
        erro("config inválida: %s" % CONFIG)


def raiz():
    valor = os.environ.get("CDS_RAIZ") or config().get("raiz")
    if not valor:
        erro("raiz não definida. Use: projeto.py raiz --definir <pasta>")
    return Path(valor).expanduser()


def raiz_acessivel():
    r = raiz()
    # só cria a própria raiz: pai ausente indica disco desmontado ou caminho errado
    if not r.is_dir() and not r.parent.is_dir():
        erro("raiz inacessível (disco desmontado?): %s" % r)
    return r


def clientes(r):
    return sorted(p.name for p in r.iterdir() if (p / "_marca").is_dir()) if r.is_dir() else []


def parecidos(nome, lista):
    chave = nome.replace("-", "")
    achados = []
    for c in lista:
        outro = c.replace("-", "")
        if c != nome and (outro == chave or chave in outro or outro in chave
                          or difflib.SequenceMatcher(None, chave, outro).ratio() >= 0.8):
            achados.append(c)
    return achados


def criar_arquivo(destino, conteudo):
    if not destino.exists():
        destino.write_text(conteudo, encoding="utf-8")


def modelo(nome, **campos):
    texto = (SKILL / "templates" / nome).read_text(encoding="utf-8")
    for chave, valor in campos.items():
        texto = texto.replace("{{%s}}" % chave, valor)
    return texto


def cmd_raiz(a):
    if a.definir:
        destino = Path(a.definir).expanduser().resolve()
        if not destino.parent.is_dir():
            erro("pasta pai não existe: %s" % destino.parent)
        dados = config()
        dados["raiz"] = str(destino)
        CONFIG.write_text(json.dumps(dados, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("raiz: %s%s" % (raiz(), "" if raiz().is_dir() else " (ainda não criada)"))
    for b in config().get("bibliotecas_externas", []):
        print("biblioteca externa (somente leitura): %s" % b)


def cmd_listar(_):
    r = raiz_acessivel()
    for c in clientes(r):
        camp = sorted(p.name for p in (r / c).iterdir() if p.is_dir() and p.name != "_marca")
        print("%s: %s" % (c, ", ".join(camp) or "(sem campanhas)"))
    if not clientes(r):
        print("nenhum cliente em %s" % r)


def avisar_aprendizados():
    valor = os.environ.get("CDS_APRENDIZADOS") or config().get("aprendizados")
    if valor:
        p = Path(valor).expanduser()
        print("aprendizados gerais (considere os confirmados): %s" % p if p.is_file() else "aprendizados gerais indisponíveis: %s" % p)


def cmd_marca(a):
    r, nome = raiz_acessivel(), slug(a.cliente)
    lista = clientes(r)
    marca = r / nome / "_marca"
    if marca.is_dir():
        print("cliente: %s\nperfil: %s" % (nome, marca / "perfil.md"))
        for d in MARCA_DIRS:
            itens = sorted(p.name for p in (marca / d).glob("*") if not p.name.startswith("."))
            if itens:
                print("  %s/: %s%s" % (d, ", ".join(itens[:12]), " …(+%d)" % (len(itens) - 12) if len(itens) > 12 else ""))
    else:
        print("sem perfil para '%s' em %s" % (nome, r))
    avisar_aprendizados()
    if parecidos(nome, lista):
        print("ATENÇÃO nomes parecidos (confirme se é o mesmo cliente): " + ", ".join(parecidos(nome, lista)))
    for base in config().get("bibliotecas_externas", []):
        base = Path(base)
        if not base.is_dir():
            print("biblioteca externa indisponível: %s" % base)
            continue
        if (base / nome).is_dir():
            print("em biblioteca externa (somente leitura, copie o necessário): %s" % (base / nome))
        else:
            perto = parecidos(nome, [p.name for p in base.iterdir() if p.is_dir()])
            if perto:
                print("parecidos em %s (confirme antes de usar): %s" % (base, ", ".join(perto)))


def cmd_novo(a):
    r, cli, camp = raiz_acessivel(), slug(a.cliente), slug(a.campanha)
    if camp == "marca":
        erro("nome de campanha reservado")
    lista = clientes(r)
    if cli not in lista and parecidos(cli, lista) and not a.cliente_novo:
        erro("'%s' parece com: %s. Use o nome existente ou confirme com --cliente-novo." % (cli, ", ".join(parecidos(cli, lista))))
    marca, pasta = r / cli / "_marca", r / cli / camp
    existia = pasta.is_dir()
    for d in MARCA_DIRS:
        (marca / d).mkdir(parents=True, exist_ok=True)
    criar_arquivo(marca / "perfil.md", modelo("perfil-marca.md", CLIENTE=a.cliente))
    criar_arquivo(marca / "historico.md", "# Histórico: %s\n\nData | pedido ou aprovação | ajuste\n" % a.cliente)
    criar_arquivo(marca / "referencias-aprovadas" / "indice.md", "# Referências aprovadas: %s\n" % a.cliente)
    for d in CAMPANHA_DIRS:
        (pasta / d).mkdir(parents=True, exist_ok=True)
    criar_arquivo(pasta / "01-briefing" / "briefing.md", modelo("briefing.md", CLIENTE=a.cliente, CAMPANHA=a.campanha))
    print("%s: %s" % ("campanha já existia (nada sobrescrito)" if existia else "campanha criada", pasta))
    print("perfil: %s%s" % (marca / "perfil.md", "" if cli in lista else " (novo: preencher)"))
    print("data: %s" % datetime.date.today().isoformat())


def cmd_arquivo(a):
    pasta = Path(a.pasta).resolve()
    if not (pasta / "06-exportacoes").is_dir():
        erro("não parece uma pasta de campanha: %s" % pasta)
    formato = slug(a.formato)
    # pasta criada à mão também gera nome válido
    partes = [slug(pasta.parent.name), slug(pasta.name), formato] + ([slug(a.variacao)] if a.variacao else [])
    prefixo = "_".join(partes) + "_v"
    versoes = [0]
    # versão usada em exportação OU editável está ocupada: evita sobrescrever rascunho
    for area in ("04-editaveis", "06-exportacoes"):
        for p in (pasta / area).rglob("*"):
            m = re.fullmatch(re.escape(prefixo) + r"(\d+)(?:\..*)?", p.name, re.IGNORECASE)  # arquivo ou pasta
            if m:
                versoes.append(int(m.group(1)))
    nome = "%s%02d.%s" % (prefixo, max(versoes) + 1, a.ext.lstrip("."))
    destino = pasta / "06-exportacoes"
    if formato in ("feed", "stories"):
        destino = destino / formato
    print(destino / nome)
    print("editável (mesmo nome, troque a extensão): %s" % (pasta / "04-editaveis" / nome.rsplit(".", 1)[0]))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("raiz", help="mostra ou define a pasta dos clientes")
    s.add_argument("--definir")
    s.set_defaults(f=cmd_raiz)
    sub.add_parser("listar", help="clientes e campanhas").set_defaults(f=cmd_listar)
    s = sub.add_parser("marca", help="localiza perfil e assets de um cliente")
    s.add_argument("cliente")
    s.set_defaults(f=cmd_marca)
    s = sub.add_parser("novo", help="cria campanha (e a marca, se nova)")
    s.add_argument("--cliente", required=True)
    s.add_argument("--campanha", required=True)
    s.add_argument("--cliente-novo", action="store_true", help="confirma cliente distinto de nome parecido")
    s.set_defaults(f=cmd_novo)
    uso = "próxima versão livre; chame uma vez por peça e versão, antes de salvar o editável"
    s = sub.add_parser("arquivo", help=uso, description=uso)
    s.add_argument("--pasta", required=True)
    s.add_argument("--formato", required=True, help="feed, stories ou outro (ex.: banner)")
    s.add_argument("--variacao")
    s.add_argument("--ext", default="png")
    s.set_defaults(f=cmd_arquivo)
    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
