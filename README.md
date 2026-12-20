# APS Brasil

Ferramentas experimentais para equipes de atenção primária. Projeto independente, sem vínculo institucional ou validação clínica formal.

## Uso offline
Baixe [index.html](index.html) pelo botão Download raw file e abra no navegador com JavaScript. O arquivo inclui o código completo. Só as referências externas exigem internet. Utilize dados fictícios ou agregados e não inclua identificadores. O aplicativo não grava os campos em banco de dados. Impressões e PDFs podem deixar cópias no dispositivo.

- Indicadores locais. O exemplo usa 24 de 200 consultas com encaminhamento (12%), 9 faltas em 180 agendamentos válidos (5%) e 21 justificativas em 24 pedidos auditados (87,5%). Cada denominador é independente. Essas medidas não reproduzem indicadores oficiais do SUS.
- Calculadoras. IMC em kg/m² e CKD-EPI 2021 para adultos com creatinina estável. Os limites de entrada são técnicos. Confira as unidades. Resultados arredondados a duas casas. Não automatiza diagnóstico nem ajuste de medicamentos.
- Encaminhamentos. Rascunho ambulatorial para revisão profissional, com CID opcional informado pelo usuário.
- Gestão. Fila projetada = máximo entre zero e fila inicial + entradas − vagas. Plano de melhoria com responsável e prazo.
- Protocolos. Resumos sobre avaliação renal e pressão arterial. Fontes clínicas vinculadas em cada módulo. Revisar antes de uso assistencial.

## Referências técnicas
Implementação original em JavaScript da [equação NKF](https://www.kidney.org/professionals/ckd-epi-creatinine-equation-2021) de [Inker et al.](https://pubmed.ncbi.nlm.nih.gov/34554658/). Referência de código consultada para comparação da fórmula em R, [nephroj/medutils](https://rdrr.io/github/nephroj/medutils/src/R/ckd_epi.R). Sem dependência desse pacote.

## Verificação
Em ambiente com Python, Playwright e Chromium, execute python teste.py. Os testes de interface usam dados sintéticos. Para contribuir, descreva o problema, apresente fontes e inclua um caso de teste sem dados de pacientes.

Licença MIT. Consulte LICENSE.

## Evolução SOAP

Na aba SOAP, escolha o atendimento para ver lembretes de registro. Preencha história, exame ou resultados, avaliação e plano. A ferramenta organiza os dados digitados, sem inferir diagnósticos, códigos ou condutas. Os títulos podem ficar em caixa alta, preservando a caixa das unidades no corpo. Alterações no formulário invalidam a prévia. Revise novamente antes de copiar ou imprimir.

O encaminhamento usa história, exame, avaliação, resultados e CID originais após confirmação. Especialidade, tratamentos e justificativa ficam para revisão manual. Novo atendimento limpa ambos os formulários, sem apagar cópias externas ou a área de transferência. Não há integração com o PEC nem armazenamento longitudinal. Confira separadamente os campos estruturados exigidos no sistema local.

Referência de organização [Ministério da Saúde, Manual do PEC, Atendimentos](https://sisaps.saude.gov.br/sistemas/esusaps/docs/manual/PEC/PEC_05_atendimentos/).

## Ultrassom em adultos

Selecione um padrão, informe a lateralidade renal e marque somente os sinais observados. O diâmetro opcional é em milímetros. Revise a impressão e acrescente ao campo de exames do SOAP. Para outro achado no mesmo atendimento, volte à aba e limpe o achado anterior. Para trocar de atendimento, use Novo atendimento no SOAP. Confira também o conteúdo da área de transferência.

Os cinco padrões são exemplos didáticos de USG abdominal e urinária. Não constituem ranking de prevalência, protocolo oficial do SUS, interpretação automática de imagens ou laudo validado. Exigem todos os sinais listados para sugerir um padrão. A falta de um deles não exclui doença. Consulte os links em Fontes e limites. Execute node teste-us.cjs para testar a lógica.
