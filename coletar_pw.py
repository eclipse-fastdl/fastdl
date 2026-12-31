#!/usr/bin/env python3
"""Junta os modelos p_ e w_ do FastDL num zip (so le, nao altera nada).
Uso: python3 coletar_pw.py [pasta_do_fastdl]"""
import sys, zipfile
from pathlib import Path

BASE = Path(sys.argv[1] if len(sys.argv) > 1 else "/home/josuel/ECLIPSE/fastdl")
SAIDA = Path.home() / "pw_models.zip"

# usados pelos plugins ativos e pelos .ini
NECESSARIOS = """
p_awp_gold p_buffbaretta p_chainsaw p_janus1 p_janus7 p_laserminiguna p_laserminigunb
p_railcannon p_rpg p_sfsniper p_sftornado p_thanatos9a p_thanatos9b p_thanatos9c
t9/p_skull_t9 x/p_thanatos7 x/w_thanatos7 CSO/p_guillotine CSO/p_plasmagun_6 CSO/w_plasmagun_6
CSO/p_sfpistol CSO/w_sfpistol csnz/p_starchaserar csnz/w_starchaserar
zm_es/p_bombjump_lz zm_es/w_bombjump_lz zm_es/p_frost zm_es/p_fire zm_es/p_flare zm_es/p_m249_surv
ozzy1/w_flashbang ozzy1/w_hegrenade ozzy1/w_smokegrenade
w_buffbaretta w_janus1 w_janus7 w_laserminigun w_railcannon w_sfsniper w_sftornado
""".split()

if not (BASE / "models").is_dir():
    sys.exit(f"Nao achei a pasta {BASE / 'models'}")

achados = sorted(
    f for f in (BASE / "models").rglob("*")
    if f.is_file() and f.suffix.lower() == ".mdl"
    and (f.name.lower().startswith(("p_", "w_")) or f.name.lower() == "weapons.mdl")
)
nomes = [f.relative_to(BASE).as_posix() for f in achados]
faltando = [n for n in NECESSARIOS if f"models/{n}.mdl".lower() not in {x.lower() for x in nomes}]

relatorio = [f"{f.stat().st_size:>10}  {n}" for f, n in zip(achados, nomes)]
relatorio += ["", "FALTANDO:"] + [f"models/{n}.mdl" for n in faltando]

with zipfile.ZipFile(SAIDA, "w", zipfile.ZIP_DEFLATED) as z:
    for f, n in zip(achados, nomes):
        z.write(f, n)
    z.writestr("relatorio.txt", "\n".join(relatorio) + "\n")

print(f"{len(achados)} modelos -> {SAIDA} ({SAIDA.stat().st_size / 1048576:.1f} MB)")
print(f"{len(faltando)} da lista nao encontrados" + (":" if faltando else ""))
for n in faltando:
    print("  models/" + n + ".mdl")
