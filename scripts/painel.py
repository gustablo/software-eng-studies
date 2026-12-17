#!/usr/bin/env python3
"""Gera painel.html: um painel visual do progresso, a partir dos arquivos do repo.

Uso: python3 scripts/painel.py   (rode da raiz do repositório)
Só usa a biblioteca padrão do Python.
"""
import glob
import html
import math
import os
import re

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CRITERIOS = [("Produto", 2.0), ("Requisitos", 1.0), ("Arquitetura", 2.0), ("Dados", 1.5),
             ("Escala", 1.5), ("Trade-offs", 1.0), ("Reviravolta", 1.0)]
CRITERIOS_OFICINA = [("Entendimento", 1.5), ("Correção", 2.0), ("Design", 2.0), ("Testes", 1.5),
                     ("Complexidade", 1.0), ("Explicação", 1.0), ("Reviravolta", 1.0)]
TIPOS = {"E": ("", ""), "M": ("missao", "sênior"), "D": ("dados", "dados"), "O": ("oficina", "código"),
         "C": ("entrevista", "entrevista")}


def ler(caminho):
    try:
        with open(os.path.join(RAIZ, caminho), encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return ""


def br(v):
    return f"{v:.1f}".replace(".", ",")


def num(txt):
    try:
        return float(txt.strip().replace(",", "."))
    except ValueError:
        return None


def linhas_tabela(texto):
    """Linhas de dados das tabelas markdown (sem cabeçalho nem separador)."""
    out = []
    for linha in texto.splitlines():
        if not linha.startswith("|") or re.match(r"^\|[\s\-|:]+\|$", linha):
            continue
        out.append([c.strip() for c in linha.strip().strip("|").split("|")])
    return out[1:] if out else []


# ---------- dados ----------
etapas = []  # itens da jornada, na ordem
for linha in ler("jornada.md").splitlines():
    m = re.match(r"^\|\s*([EMDOC]\d+)\s*\|\s*\[(.+?)\]\((.+?)\)", linha)
    if not m:
        continue
    status = re.search(r"\*\*Status:\*\*\s*(.+)", ler(m.group(3)))
    st = status.group(1).strip().lower() if status else "não iniciada"
    st = {"concluído": "concluída", "não iniciado": "não iniciada"}.get(st, st)  # treinos usam o masculino
    etapas.append({"n": m.group(1), "titulo": m.group(2).replace("Treino de dados: ", ""),
                   "tipo": m.group(1)[0], "status": st})

notas = []
for c in linhas_tabela(ler("progresso/notas.md")):
    if len(c) < 12:
        continue
    nota = num(c[10])
    if nota is None:
        continue
    notas.append({"data": c[0], "etapa": c[1], "tentativa": c[2],
                  "crit": [num(x) for x in c[3:10]], "nota": nota, "resultado": c[11],
                  "auto": num(c[12]) if len(c) > 12 else None, "tipo": "E"})

for c in linhas_tabela(ler("progresso/notas-oficina.md")):
    if len(c) < 12 or num(c[10]) is None:
        continue
    notas.append({"data": c[0], "etapa": c[1], "tentativa": c[2], "crit": [num(x) for x in c[3:10]],
                  "nota": num(c[10]), "resultado": c[11], "auto": num(c[12]) if len(c) > 12 else None, "tipo": "O"})

for c in linhas_tabela(ler("progresso/notas-dados.md")):
    if len(c) < 12 or num(c[10]) is None:
        continue
    notas.append({"data": c[0], "etapa": c[1], "tentativa": c[2], "crit": [None] * 7, "nota": num(c[10]),
                  "resultado": c[11], "auto": num(c[12]) if len(c) > 12 else None, "tipo": "D"})

for arquivo, tipo in (("progresso/notas-senior.md", "M"), ("progresso/notas-entrevistas.md", "C")):
    for c in linhas_tabela(ler(arquivo)):
        if len(c) < 11 or num(c[9]) is None:
            continue
        notas.append({"data": c[0], "etapa": c[1], "tentativa": c[2], "crit": [None] * 7, "nota": num(c[9]),
                      "resultado": c[10], "auto": num(c[11]) if len(c) > 11 else None, "tipo": tipo})
notas.sort(key=lambda d: d["data"])

reunioes = [{"data": c[0], "nota": num(c[6])} for c in linhas_tabela(ler("progresso/reunioes.md"))
            if len(c) > 6 and num(c[6]) is not None]

mapa = []
for linha in ler("progresso/estado.md").splitlines():
    m = re.match(r"^(\S.*?)\s+[█▓▒░]+\s+(\d)/5", linha)
    if m:
        mapa.append((m.group(1).strip(), int(m.group(2))))

conceitos = [c for c in linhas_tabela(ler("conceitos/README.md")) if c and c[0]]
hoje = __import__("datetime").date.today().isoformat()
vencidas = [c for c in conceitos if len(c) > 5 and c[5] and c[5] <= hoje]
autos = [abs(d["auto"] - d["nota"]) for d in notas if d["auto"] is not None]
calib = sum(autos) / len(autos) if autos else None
sessoes = len([c for c in linhas_tabela(ler("progresso/historico.md")) if c and c[0]])
estado = ler("progresso/estado.md")
etapa_atual = re.search(r"\*\*(?:Item atual da jornada|Etapa atual):\*\*\s*(.+)", estado)
proxima = re.search(r"## Próxima ação\s+(.+?)(?:\n## |\Z)", estado, re.S)

# ---------- gráficos SVG ----------
esc = html.escape


def radar(pontos):
    if not pontos:
        return "<p class='vazio'>O mapa aparece depois do diagnóstico.</p>"
    n, cx, cy, r = len(pontos), 230, 200, 140
    ang = [(-math.pi / 2) + 2 * math.pi * i / n for i in range(n)]
    svg = [f"<svg viewBox='-70 0 600 400' class='radar' role='img' aria-label='Mapa de habilidades'>"]
    for nivel in range(1, 6):
        rr = r * nivel / 5
        pts = " ".join(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}" for a in ang)
        svg.append(f"<polygon points='{pts}' class='grade'/>")
    for (nome, _), a in zip(pontos, ang):
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        svg.append(f"<line x1='{cx}' y1='{cy}' x2='{x:.1f}' y2='{y:.1f}' class='grade'/>")
        lx, ly = cx + (r + 18) * math.cos(a), cy + (r + 18) * math.sin(a)
        anchor = "middle" if abs(math.cos(a)) < 0.3 else ("start" if math.cos(a) > 0 else "end")
        svg.append(f"<text x='{lx:.1f}' y='{ly + 4:.1f}' text-anchor='{anchor}' class='rotulo'>{esc(nome)}</text>")
    pts = " ".join(f"{cx + r * v / 5 * math.cos(a):.1f},{cy + r * v / 5 * math.sin(a):.1f}"
                   for (_, v), a in zip(pontos, ang))
    svg.append(f"<polygon points='{pts}' class='area'/>")
    for (_, v), a in zip(pontos, ang):
        svg.append(f"<circle cx='{cx + r * v / 5 * math.cos(a):.1f}' cy='{cy + r * v / 5 * math.sin(a):.1f}' r='3.5' class='ponto'/>")
    svg.append("</svg>")
    return "".join(svg)


def linha_notas(dados):
    if not dados:
        return "<p class='vazio'>O gráfico aparece depois do primeiro desafio avaliado.</p>"
    w, h, ml, mb, mt = 1000, 260, 70, 40, 20
    largura = w - ml - 70
    altura = h - mb - mt
    passo = largura / max(len(dados) - 1, 1)
    svg = [f"<svg viewBox='0 0 {w} {h}' class='linha' role='img' aria-label='Evolução das notas'>"]
    for v in (0, 5, 7, 10):
        y = mt + altura * (1 - v / 10)
        cls = "meta" if v == 7 else "grade"
        svg.append(f"<line x1='{ml}' y1='{y:.1f}' x2='{w - 14}' y2='{y:.1f}' class='{cls}'/>"
                   f"<text x='{ml - 6}' y='{y + 4:.1f}' text-anchor='end' class='rotulo'>{v}</text>")
    pts = [(ml + i * passo if len(dados) > 1 else ml + largura / 2, mt + altura * (1 - d["nota"] / 10))
           for i, d in enumerate(dados)]
    if len(pts) > 1:
        svg.append("<polyline points='" + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "' class='traco'/>")
    for (x, y), d in zip(pts, dados):
        cls = ("ponto " + (TIPOS[d["tipo"]][0] or "ok")) if d["nota"] >= 7 else "ponto ruim"
        svg.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='5' class='{cls}'><title>{esc(d['etapa'])} "
                   f"({esc(d['tentativa'])}): {br(d['nota'])}</title></circle>"
                   f"<text x='{x:.1f}' y='{y - 10:.1f}' text-anchor='middle' class='valor'>{br(d['nota'])}</text>"
                   f"<text x='{x:.1f}' y='{h - mb + 18:.1f}' text-anchor='middle' class='rotulo'>{esc(d['etapa'][:18])}</text>")
    svg.append("</svg>")
    return "".join(svg)


def barras_criterios(dados, tipo="E", criterios=CRITERIOS):
    dados = [d for d in dados if d["tipo"] == tipo]
    if not dados:
        return "<p class='vazio'>Aparece depois do primeiro desafio avaliado.</p>"
    linhas = []
    for i, (nome, maximo) in enumerate(criterios):
        vals = [d["crit"][i] for d in dados if d["crit"][i] is not None]
        pct = (sum(vals) / len(vals) / maximo * 100) if vals else 0
        cls = "ok" if pct >= 70 else ("medio" if pct >= 50 else "ruim")
        linhas.append(f"<div class='barra'><span>{nome}</span><div class='trilho'>"
                      f"<div class='cheio {cls}' style='width:{pct:.0f}%'></div></div><b>{pct:.0f}%</b></div>")
    return "".join(linhas)


ICONE = {"concluída": "✅", "em andamento": "👉", "não iniciada": "·"}


def tag(tipo):
    classe, rotulo = TIPOS[tipo]
    return f" <em class='tag {classe}'>{rotulo}</em>" if rotulo else ""


escada = "".join(
    f"<li class='degrau {('feito' if e['status'] == 'concluída' else 'atual' if e['status'] == 'em andamento' else '')}'>"
    f"<span class='num'>{esc(e['n'])}</span><span class='nome'>{esc(e['titulo'])}{tag(e['tipo'])}</span>"
    f"<span class='st'>{ICONE.get(e['status'], '·')}</span></li>" for e in etapas)

feitas = sum(1 for e in etapas if e["status"] == "concluída")
media_reuniao = sum(r["nota"] for r in reunioes) / len(reunioes) if reunioes else None
media = sum(d["nota"] for d in notas) / len(notas) if notas else None
lista_conceitos = "".join(f"<span class='chip'>{esc(c[0])}</span>" for c in conceitos) or \
    "<p class='vazio'>Os conceitos aprendidos aparecem aqui.</p>"

pagina = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Painel de estudos</title>
<style>
:root {{ --bg:#f6f5f1; --card:#fff; --tx:#1d1d1f; --mut:#6b6b70; --ln:#e3e1da; --ac:#4f46e5; --ok:#15803d; --md:#b45309; --bad:#b91c1c; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg:#141416; --card:#1e1e22; --tx:#ececf0; --mut:#9a9aa3; --ln:#2e2e35; --ac:#818cf8; --ok:#4ade80; --md:#fbbf24; --bad:#f87171; }} }}
* {{ box-sizing:border-box; }}
body {{ margin:0; font:15px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif; background:var(--bg); color:var(--tx); }}
main {{ max-width:1100px; margin:auto; padding:28px 20px 60px; }}
h1 {{ font-size:26px; margin:0 0 4px; }} h2 {{ font-size:15px; margin:0 0 14px; color:var(--mut); font-weight:600; text-transform:uppercase; letter-spacing:.04em; }}
.sub {{ color:var(--mut); margin:0 0 24px; }}
.kpis {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(160px,1fr)); gap:12px; margin-bottom:16px; }}
.kpi, .card {{ background:var(--card); border:1px solid var(--ln); border-radius:14px; padding:16px 18px; }}
.kpi b {{ display:block; font-size:28px; font-variant-numeric:tabular-nums; }} .kpi span {{ color:var(--mut); font-size:13px; }}
.grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(340px,1fr)); gap:16px; margin-bottom:16px; }}
.escada {{ list-style:none; margin:0; padding:0; display:flex; flex-direction:column-reverse; gap:6px; }}
.degrau {{ display:flex; align-items:center; gap:10px; padding:4px 10px; font-size:14px; border-radius:9px; border:1px solid var(--ln); color:var(--mut); }}
.degrau.feito {{ color:var(--tx); border-color:color-mix(in srgb,var(--ok) 40%,var(--ln)); }}
.degrau.atual {{ color:var(--tx); border-color:var(--ac); box-shadow:0 0 0 2px color-mix(in srgb,var(--ac) 25%,transparent); font-weight:600; }}
.num {{ font-variant-numeric:tabular-nums; width:30px; color:var(--mut); }} .nome {{ flex:1; }}
svg {{ width:100%; height:auto; }} .grade {{ fill:none; stroke:var(--ln); }} .meta {{ stroke:var(--ok); stroke-dasharray:4 4; }}
.area {{ fill:color-mix(in srgb,var(--ac) 22%,transparent); stroke:var(--ac); stroke-width:2; }}
.ponto {{ fill:var(--ac); }} .ponto.ok {{ fill:var(--ok); }} .ponto.ruim {{ fill:var(--bad); }} .ponto.missao {{ fill:#9333ea; }} .ponto.dados {{ fill:#0891b2; }} .ponto.oficina {{ fill:#db2777; }} .ponto.entrevista {{ fill:#d97706; }}
.tag {{ font-style:normal; font-size:11px; padding:1px 7px; border-radius:99px; background:color-mix(in srgb,#9333ea 18%,transparent); color:#9333ea; margin-left:6px; }}
.tag.dados {{ background:color-mix(in srgb,#0891b2 18%,transparent); color:#0891b2; }} .tag.oficina {{ background:color-mix(in srgb,#db2777 18%,transparent); color:#db2777; }} .tag.entrevista {{ background:color-mix(in srgb,#d97706 18%,transparent); color:#d97706; }}
h2 small {{ text-transform:none; font-weight:400; letter-spacing:0; }}
.traco {{ fill:none; stroke:var(--ac); stroke-width:2.5; }}
.rotulo {{ fill:var(--mut); font-size:11px; }} .valor {{ fill:var(--tx); font-size:12px; font-weight:600; }}
.barra {{ display:grid; grid-template-columns:96px 1fr 44px; align-items:center; gap:10px; margin:8px 0; font-size:14px; }}
.barra b {{ text-align:right; font-variant-numeric:tabular-nums; }}
.trilho {{ height:10px; background:var(--ln); border-radius:99px; overflow:hidden; }}
.cheio {{ height:100%; border-radius:99px; }} .cheio.ok {{ background:var(--ok); }} .cheio.medio {{ background:var(--md); }} .cheio.ruim {{ background:var(--bad); }}
.chip {{ display:inline-block; padding:4px 10px; margin:0 6px 6px 0; border-radius:99px; border:1px solid var(--ln); font-size:13px; }}
.vazio {{ color:var(--mut); font-style:italic; }}

.coluna {{ display:flex; flex-direction:column; gap:16px; }}
.prox {{ border-left:3px solid var(--ac); }}
</style></head><body><main>
<h1>Painel de estudos</h1>
<p class="sub">Código, system design e produto · agora: {esc(etapa_atual.group(1).strip() if etapa_atual else '—')}</p>
<section class="kpis">
  <div class="kpi"><b>{feitas}/{len(etapas)}</b><span>itens da jornada concluídos</span></div>
  <div class="kpi"><b>{br(media) if media is not None else '—'}</b><span>nota média</span></div>
  <div class="kpi"><b>{br(notas[-1]['nota']) if notas else '—'}</b><span>última nota</span></div>
  <div class="kpi"><b>{len(conceitos)}</b><span>conceitos aprendidos</span></div>
  <div class="kpi"><b>{sessoes}</b><span>sessões</span></div>
  <div class="kpi"><b>{br(media_reuniao) if media_reuniao is not None else '—'}</b><span>nota média nas reuniões</span></div>
  <div class="kpi"><b>{len(vencidas)}</b><span>revisões vencidas hoje</span></div>
  <div class="kpi"><b>{('±' + br(calib)) if calib is not None else '—'}</b><span>erro da minha autoavaliação</span></div>
</section>
<div class="card prox" style="margin-bottom:16px"><h2>Próxima ação</h2>{esc(proxima.group(1).strip() if proxima else '—')}</div>
<section class="grid">
  <div class="card"><h2>A jornada</h2><ol class="escada">{escada}</ol></div>
  <div class="coluna">
    <div class="card"><h2>Mapa de habilidades</h2>{radar(mapa)}</div>
    <div class="card"><h2>Onde ganho e perco pontos <small>(system design)</small></h2>{barras_criterios(notas)}</div>
    <div class="card"><h2>Onde ganho e perco pontos <small>(oficinas de código)</small></h2>{barras_criterios(notas, "O", CRITERIOS_OFICINA)}</div>
  </div>
</section>
<div class="card" style="margin-bottom:16px"><h2>Evolução das notas <small>(verde: etapa · roxo: missão · azul: treino de dados · rosa: oficina · laranja: entrevista · vermelho: abaixo de 7)</small></h2>{linha_notas(notas)}</div>
<div class="card" style="margin-bottom:16px"><h2>Rodadas de reunião</h2>{linha_notas([{"etapa": r["data"][5:], "tentativa": "", "nota": r["nota"]} for r in reunioes]) if reunioes else "<p class='vazio'>Cada sessão tem uma rodada de reunião. A evolução aparece aqui.</p>"}</div>
<div class="card"><h2>Conceitos</h2>{lista_conceitos}</div>
</main></body></html>
"""

with open(os.path.join(RAIZ, "painel.html"), "w", encoding="utf-8") as f:
    f.write(pagina)
print("painel.html atualizado")
