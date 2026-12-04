# Executar no Colab com `%run -i salvar_artefatos.py` (usa as variáveis da sessão).
# Salva modelos, históricos e probabilidades para o relatório não precisar retreinar.
import json, os, shutil
import numpy as np

os.makedirs("artefatos", exist_ok=True)

mlp.save("artefatos/mlp.keras")
cnn_simples.save("artefatos/cnn_simples.keras")
cnn.save("artefatos/cnn_profunda.keras")
for k, m in enumerate(modelos):
    m.save(f"artefatos/cnn_ens_{k}.keras")

with open("artefatos/historicos.json", "w") as f:
    json.dump({nome: {met: [float(v) for v in vals] for met, vals in h.items()}
               for nome, h in historicos.items()}, f)
with open("artefatos/resultados.json", "w") as f:
    json.dump({nome: {k: float(v) for k, v in r.items()} for nome, r in resultados.items()}, f)

np.save("artefatos/probs_test_ens.npy", probs_test)
np.save("artefatos/probs_aval_ens.npy", np.stack([m.predict(X_aval, verbose=0) for m in modelos]))

shutil.make_archive("artefatos", "zip", ".", "artefatos")
for f in sorted(os.listdir("artefatos")):
    print(f, round(os.path.getsize(f"artefatos/{f}") / 1e6, 2), "MB")
print("artefatos.zip:", round(os.path.getsize("artefatos.zip") / 1e6, 1), "MB")
