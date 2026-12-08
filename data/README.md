# data/

Input data for the figures. Add one file per figure, named after the
figure it feeds, e.g. `figura-36.csv`.

If the original data was lost, document its source here instead of
inventing numbers: where it came from, which notebook/page, and what
was recovered from the published figure.

## Dados digitalizados vs. esquemas puros

### Figuras que precisam de dados digitalizados (36 e 37)

- **`figura-36.csv`** — RA/RB vs. campo magnético B (0–68 T) para T = 4, 10, 15, 50, 80 e 150 K.
  Reprodução da figura publicada em PIERRE et al. (2026, p. 13), LNCMI Annual
  Report 2025 (CNRS); os dados brutos do LNCMI não estavam disponíveis.
  Os valores atuais são uma **digitalização aproximada**: patamar de campo
  baixo ≈ 1,16 e mínimos perto de 55 T (4 K ≈ 0,90; 10 K ≈ 0,94; 15 K ≈ 0,97;
  50 K ≈ 1,04; 80 K ≈ 1,07; 150 K ≈ 1,11), conforme a Tabela 4 da
  dissertação (p. 53), com uma gaussiana de largura σ ≈ 11 T e ruído
  ilustrativo. **Não são dados medidos.** Para reproduzir a figura exata é
  preciso digitalizar a figura publicada (ex.: WebPlotDigitizer) e substituir
  este CSV pelos pontos reais.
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
