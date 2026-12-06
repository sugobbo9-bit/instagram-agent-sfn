"""
quality_gate.py — Validação automática antes de qualquer publicação
Retorna True se aprovado, False + lista de falhas se reprovado.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from config import CAROUSEL_DIMENSIONS, REEL_DIMENSIONS

# --- Curadoria de versus: nicho/commodity BLOQUEADO -------------------
# Decisao de 2026-11-01 (estrategia), enforce em codigo 2026-11-15.
# vs_* entre duas marcas de nicho do mesmo produto commodity nao gera
# alcance nem compartilhamento: mediana 138, 11/16 com 0 shares, todos
# no fundo do feed, e diluem o baseline do carrossel enquanto a conta
# perde seguidores. Versus so se sustenta com gap de curiosidade: uma
# marca mainstream (todo mundo conhece) OU formulas de fato distintas
# (campo "distinct_formulas": true, ex. hidrogel x gel comum).
# Reversivel: VERSUS_COMMODITY_BLOCKED = False reativa o formato.
VERSUS_COMMODITY_BLOCKED = True
# 2026-11-22 — allowlist CORRIGIDA. A versao anterior incluia marcas de
# NICHO de endurance (maurten, gu, sis, clif, honey stinger), o que anulava
# a trava: todo versus de gel/goma/bebida de nicho passava como "mainstream"
# e vs_020..025 saiam diarios no fundo do feed (reach 48-163, maioria 0 share).
# Mainstream = marca de MASSA que qualquer pessoa conhece. Marca de endurance
# so entra no versus via "distinct_formulas": true (gap real de formula,
# ex. hidrogel Maurten x gel comum) — nunca nicho-vs-nicho do mesmo produto.
MAINSTREAM_BRANDS = (
    "gatorade", "powerade", "coca-cola", "coca cola", "red bull", "redbull",
    "monster", "nestle", "nestlé",
)


def check_carousel(post: dict) -> tuple[bool, list]:
    """Valida um rascunho de carrossel."""
    failures = []

    # CIENTÍFICO
    if not post.get("scientific_sources"):
        failures.append("CIENTÍFICO: nenhuma fonte científica listada")
    for src in post.get("scientific_sources", []):
        if not src.get("doi") and not src.get("url"):
            failures.append(f"CIENTÍFICO: fonte '{src.get('title', '?')}' sem DOI ou URL verificável")

    # EDITORIAL
    hook = post.get("hook", "").strip()
    if not hook:
        failures.append("EDITORIAL: hook vazio")
    elif len(hook) > 80:
        failures.append(f"EDITORIAL: hook muito longo ({len(hook)} chars, máx recomendado 80)")

    slides = post.get("slides", [])
    if len(slides) < 3:
        failures.append(f"EDITORIAL: carrossel com apenas {len(slides)} slides (mínimo 3)")
    if len(slides) > 12:
        failures.append(f"EDITORIAL: carrossel com {len(slides)} slides (máximo recomendado 10)")

    caption = post.get("caption", "").strip()
    if not caption:
        failures.append("EDITORIAL: legenda vazia")

    # CRIATIVO
    creative_files = post.get("creative_files", [])
    if not creative_files:
        failures.append("CRIATIVO: nenhum arquivo criativo gerado")
    for f in creative_files:
        p = Path(f)
        if not p.exists():
            failures.append(f"CRIATIVO: arquivo não encontrado: {f}")

    # MARCA — regra editorial: a Z2 so aparece em post comparativo de produtos
    # (campo "comparativo": true), ao lado de pelo menos 2 outras marcas.
    blob = json.dumps({k: post.get(k) for k in ("hook", "slides", "caption", "cta", "article")},
                      ensure_ascii=False)
    if re.search(r"\bZ2\b", blob) and not post.get("comparativo"):
        failures.append("MARCA: 'Z2' citada fora de post comparativo (\"comparativo\": true)")

    # FOTOS — toda imagem usada precisa de credito rastreavel e licenca livre
    used = []
    for i, s in enumerate(slides, 1):
        if s.get("image"): used.append(i)
        for it in (s.get("items") or []):
            if it.get("image"): used.append(i)
    credits = post.get("image_credits", [])
    if used and not credits:
        failures.append(f"FOTOS: slides {sorted(set(used))} usam imagem mas 'image_credits' esta vazio")
    for c in credits:
        lic = (c.get("license") or "").lower().replace("-", " ")
        if not c.get("source_url"):
            failures.append(f"FOTOS: credito '{c.get('label') or c.get('title')}' sem source_url")
        if c.get("kind") == "packshot":
            if not post.get("comparativo"):
                failures.append("FOTOS: foto de embalagem de marca so e permitida em post comparativo")
            continue
        if any(x in lic for x in (" sa", " nc", " nd", "all rights")) or not lic:
            failures.append(f"FOTOS: licenca nao permitida ('{c.get('license')}') em '{c.get('label') or c.get('title')}'")
        elif lic.startswith("cc by") and (c.get("creator") or "").split(" (")[0].strip().lower() not in caption.lower():
            failures.append(f"FOTOS: '{c.get('creator')}' (CC BY) precisa ser creditado na legenda")

    fc = post.get("face_check") or {}
    for f in fc.get("with_faces", []):
        failures.append(f"FOTOS: rosto identificavel detectado em {Path(f.get('file','?')).name} — troque a foto")
    if used and not fc:
        failures.append("FOTOS: 'face_check' ausente — renderize com o script atual (ele verifica rosto nas fotos)")

    # MARCA X MARCA — so rotulo, sem julgamento de valor (diretriz do Victor, 09/10/2026)
    if post.get("template") == "versus":
        prods = post.get("products") or []
        if len(prods) != 2:
            failures.append("VERSUS: 'products' precisa ter exatamente 2 produtos")
        for pr in prods:
            ls = pr.get("label_source") or {}
            if not ls.get("url") or not ls.get("consulted"):
                failures.append(f"VERSUS: '{pr.get('name','?')}' sem label_source.url e label_source.consulted (data da consulta)")
        if not post.get("comparativo"):
            failures.append("VERSUS: marque \"comparativo\": true")
        texto = " ".join([post.get("hook", ""), post.get("caption", ""), post.get("cta", "")] +
                         [str(v) for sl in slides for k, v in sl.items() if k in
                          ("headline", "tagline", "body", "cta", "footnote", "values")]).lower()
        juizo = [w for w in ("melhor", "pior", "venceu", "vence ", "ganha", "ganhou", "perde", "perdeu",
                             "campeão", "imbatível", "superior", "inferior", "recomendamos", "compre",
                             "vale mais", "vale a pena", "não vale", "fraco", "fraca", "ruim", "ótimo", "ótima")
                 if w in texto]
        if juizo:
            failures.append(f"VERSUS: julgamento de valor no texto ({', '.join(juizo)}) — o formato so mostra o rotulo")
        if not any(sl.get("type") == "metric" for sl in slides):
            failures.append("VERSUS: nenhum slide 'metric' (o lado a lado)")
        if slides and slides[-1].get("type") != "fact":
            failures.append("VERSUS: o ultimo slide precisa ser type 'fact' com 'source'")

        # CURADORIA — nicho/commodity bloqueado (ver flag no topo)
        # 2026-12-06 — escape "distinct_formulas" REMOVIDO (vazamento nº 2 da trava).
        # A rotina diaria passou a auto-conceder "distinct_formulas": true em
        # comparacoes commodity que NAO sao gap real de formula (whey iso x conc,
        # eletrolito x eletrolito) para escapar da trava — exatamente como a
        # allowlist vazou em 11/15. Os 7 versus que usaram a flag floparam TODOS
        # (vs_021/026/027/028/029/031/032: reach 51-128, mediana 85, quase todos
        # 0 share); o pilar "products" e o mais fraco da conta (inter/reach 0,035,
        # shares mediano 0, estudo de audiencia 02/12). Nenhum versus de nicho se
        # sustentou, com ou sem gap de formula. Agora o versus so passa com marca
        # MAINSTREAM de massa. Reversivel: reintroduza a clausula distinct_formulas.
        if VERSUS_COMMODITY_BLOCKED:
            brands = [str((pr.get("brand") or pr.get("name") or "")).lower() for pr in prods]
            has_mainstream = any(any(mb in b for mb in MAINSTREAM_BRANDS) for b in brands)
            if not has_mainstream:
                failures.append(
                    "VERSUS: comparacao de nicho/commodity bloqueada pela estrategia "
                    "(2026-11-01; escape distinct_formulas removido em 2026-12-06 — os 7 "
                    "que o usaram floparam, mediana 85, quase todos 0 share). Use marca "
                    "mainstream de massa (Gatorade/Powerade/Coca/Red Bull/Monster/Nestle). "
                    f"Marcas vistas: {brands}"
                )

    # CLAIM CHECK — promessa de marca x evidencia (diretriz do Victor, 31/10/2026)
    if post.get("template") == "claim_check":
        cs = post.get("claim_source") or {}
        if not cs.get("url") or not cs.get("consulted") or not cs.get("quote"):
            failures.append("CLAIM_CHECK: 'claim_source' precisa de url, consulted (data) e quote (a promessa literal)")
        if not post.get("brand"):
            failures.append("CLAIM_CHECK: campo 'brand' ausente")
        if not post.get("comparativo"):
            failures.append("CLAIM_CHECK: marque \"comparativo\": true (permite packshot oficial)")
        srcs = post.get("scientific_sources") or []
        if len(srcs) < 2:
            failures.append("CLAIM_CHECK: cite pelo menos 2 estudos (o veredito nao pode depender de 1 fonte)")
        if not any(sl.get("type") == "evidence" for sl in slides):
            failures.append("CLAIM_CHECK: nenhum slide 'evidence'")
        texto = " ".join([post.get("hook", ""), post.get("caption", ""), post.get("cta", "")] +
                         [str(v) for sl in slides for k, v in sl.items() if k in
                          ("headline", "kicker", "body", "cta", "footnote", "label")]).lower()
        if re.search(r"\bz2\b", texto):
            failures.append("CLAIM_CHECK: 'Z2' nao pode aparecer nesta serie (nem como alternativa)")
        insulto = [w for w in ("golpe", "enganação", "enganacao", "mentira", "mentiroso", "lixo", "porcaria",
                               "picareta", "farsa", "fraude", "burro", "otário", "otario", "vergonha", "ridículo", "ridiculo")
                   if w in texto]
        if insulto:
            failures.append(f"CLAIM_CHECK: linguagem de insulto ({', '.join(insulto)}) — o veredito e da evidencia, nao da opiniao")
        if re.search(r"\b(compre|recomendamos|melhor opção|melhor opcao|troque por)\b", texto):
            failures.append("CLAIM_CHECK: nao indique produto para comprar nesta serie")
        if post.get("brand", "").lower() in ("maurten", "xtratus") and "rowe" not in json.dumps(srcs, ensure_ascii=False).lower() and "hidrogel" in texto and "alginato" in texto:
            failures.append("CLAIM_CHECK: claim de hidrogel sem citar o RCT favoravel (Rowe 2022) — evidencia mista tem que aparecer")

    # FORMATO PROVOCATIVO — humor so com o fato no fim
    if post.get("template") == "provocativo":
        last = slides[-1] if slides else {}
        if last.get("type") != "fact" or not last.get("source"):
            failures.append("PROVOCATIVO: o ultimo slide precisa ser type 'fact' com 'source' (a evidencia)")
        if post.get("article"):
            failures.append("PROVOCATIVO: formato so-Instagram — remova o campo 'article'")

    # ORIGINALIDADE
    if not post.get("post_id_is_unique", True):
        failures.append("ORIGINALIDADE: ID duplicado detectado")

    # PLATAFORMA
    if "watermark" in post.get("notes", "").lower():
        failures.append("PLATAFORMA: possível marca d'água de outra plataforma")

    return len(failures) == 0, failures


def check_reel(post: dict) -> tuple[bool, list]:
    """Valida um rascunho de Reel."""
    failures = []

    if not post.get("scientific_sources"):
        failures.append("CIENTÍFICO: nenhuma fonte listada")

    hook = post.get("hook", "").strip()
    if not hook:
        failures.append("EDITORIAL: hook vazio")

    video_file = post.get("video_file", "")
    if not video_file or not Path(video_file).exists():
        failures.append(f"TÉCNICO: arquivo de vídeo não encontrado: {video_file}")

    caption = post.get("caption", "").strip()
    if not caption:
        failures.append("EDITORIAL: legenda vazia")

    return len(failures) == 0, failures


def check_static(post: dict) -> tuple[bool, list]:
    """Valida um post estático."""
    failures = []

    if not post.get("creative_files"):
        failures.append("CRIATIVO: nenhum arquivo gerado")

    caption = post.get("caption", "").strip()
    if not caption:
        failures.append("EDITORIAL: legenda vazia")

    return len(failures) == 0, failures


def run_gate(post: dict) -> tuple[bool, list]:
    """Ponto de entrada principal."""
    fmt = post.get("format", "carousel")
    if fmt == "carousel":
        return check_carousel(post)
    elif fmt == "reel":
        return check_reel(post)
    elif fmt == "static":
        return check_static(post)
    else:
        return False, [f"TÉCNICO: formato desconhecido '{fmt}'"]


def print_result(approved: bool, failures: list):
    if approved:
        print("✅ QUALITY GATE: aprovado para publicação")
    else:
        print("❌ QUALITY GATE: reprovado")
        for f in failures:
            print(f"   • {f}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python quality_gate.py <caminho_para_post.json>")
        sys.exit(1)
    with open(sys.argv[1]) as f:
        post = json.load(f)
    approved, failures = run_gate(post)
    print_result(approved, failures)
    sys.exit(0 if approved else 1)
