"""Valida um PDF de referência, grava metadados padronizados e salva na subpasta certa de Referências/.

Uso (sempre com python3 -I):
  python3 -I ferramentas/pdf_metadados.py --src <arquivo.pdf> --pasta 3_Lacuna \
      --nome 2025_Xi_MA-4-ECRs.pdf --titulo "..." --autores "Xi Y; Liu C; ..." \
      --citacao "Neuroradiology 2025;67(11):3303-3311" --doi 10.1007/... \
      [--pmid 41065869] [--pmcid PMC...] [--palavras "meta-analise; ECR"] [--origem URL]

  python3 -I ferramentas/pdf_metadados.py --ver <arquivo.pdf>   # mostra metadados + início da 1a página

Requer: pypdf (pip install pypdf).
O script recusa arquivos que não são PDF (por exemplo, páginas HTML de paywall ou captcha).
Confira sempre o texto da 1a página impresso no final: ele precisa corresponder ao artigo.
"""
import argparse
import os
import sys

from pypdf import PdfReader, PdfWriter

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF_DIR = os.path.join(RAIZ, "Referências")


def primeira_pagina(path, n=600):
    try:
        r = PdfReader(path)
        txt = r.pages[0].extract_text() or ""
        return " ".join(txt.split())[:n], len(r.pages)
    except Exception as e:  # noqa: BLE001
        return f"<erro ao ler: {e}>", 0


def ver(path):
    r = PdfReader(path)
    print("PÁGINAS:", len(r.pages))
    for k, v in (r.metadata or {}).items():
        print(f"{k}: {v}")
    print("1ª PÁGINA:", primeira_pagina(path)[0])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--ver")
    p.add_argument("--src")
    p.add_argument("--pasta", help="subpasta de Referências/, ex.: 3_Lacuna")
    p.add_argument("--nome", help="AAAA_Sobrenome_Identificador.pdf")
    p.add_argument("--titulo")
    p.add_argument("--autores")
    p.add_argument("--citacao")
    p.add_argument("--doi", default="")
    p.add_argument("--pmid", default="")
    p.add_argument("--pmcid", default="")
    p.add_argument("--palavras", default="")
    p.add_argument("--origem", default="")
    a = p.parse_args()

    if a.ver:
        ver(a.ver)
        return

    for campo in ("src", "pasta", "nome", "titulo", "autores", "citacao"):
        if not getattr(a, campo):
            sys.exit(f"ERRO: --{campo} é obrigatório")

    with open(a.src, "rb") as fh:
        if b"%PDF" not in fh.read(1024):
            sys.exit("ERRO: não é PDF (provavelmente HTML de paywall/captcha). Não salvar.")
    texto, paginas = primeira_pagina(a.src)
    if paginas < 1:
        sys.exit(f"ERRO: PDF ilegível: {texto}")

    destino_dir = os.path.join(REF_DIR, a.pasta)
    if not os.path.isdir(destino_dir):
        sys.exit(f"ERRO: subpasta inexistente: {destino_dir}")

    writer = PdfWriter(clone_from=PdfReader(a.src))
    ids = [x for x in (f"doi:{a.doi}" if a.doi else "", f"PMID:{a.pmid}" if a.pmid else "", a.pmcid) if x]
    writer.add_metadata({
        "/Title": a.titulo,
        "/Author": a.autores,
        "/Subject": a.citacao + (f". doi:{a.doi}" if a.doi else ""),
        "/Keywords": "; ".join([x for x in (a.palavras, *ids) if x]),
        "/DOI": a.doi,
        "/Source": a.origem,
    })
    destino = os.path.join(destino_dir, a.nome)
    tmp = destino + ".tmp"
    with open(tmp, "wb") as out:
        writer.write(out)
    os.replace(tmp, destino)
    print("OK:", destino)
    print("PÁGINAS:", paginas)
    print("1ª PÁGINA (confira se é o artigo certo):", texto)


if __name__ == "__main__":
    main()
