# data/

Input data for the figures. Add one file per figure, named after the
figure it feeds, e.g. `figura-37.csv`.

If the original data was lost, document its source here instead of
inventing numbers: where it came from, which notebook/page, and what
was recovered from the published figure.

## Dados digitalizados vs. esquemas puros

### Figura que precisa de dados digitalizados (37)

- **`figura-37.csv`** — δ = 1 − Γmin (%) vs. temperatura (4–150 K),
  δ = 22,4; 19,0; 16,4; 10,3; 7,8; 4,3 %, calculada a partir dos mesmos
  mínimos da Tabela 4. Também aproximada; digitalizar a figura publicada
  para obter os valores exatos.

### Figuras puramente esquemáticas (sem dados)

As demais figuras com código (1–15, 17–22, 38 e 58) são esquemas, diagramas
ou fluxos reconstruídos com matplotlib e não precisam de arquivo de dados:
os parâmetros (ex.: D0 = 250 µC/cm² e γ = 2,5 na curva de contraste da
fig. 4; α = 0,08 µm, β = 2,0 µm, η = 0,055 na PSF dupla-gaussiana da fig. 5)
estão documentados no cabeçalho de cada script em `src/figura-NN.py` e
justificados pelo texto da dissertação.
