Histórico dos lotes e registros datados até 29/11/2026. A situação atual está no README da raiz.
# Sistema de Governança Municipal LGPD — Prova de Conceito

**Prefeitura Municipal de Hortolândia** · PoC nuclear M1a aceita e PoC ampliada iniciada de forma incremental

> ⚠️ **Somente dados fictícios.** Nenhum dado pessoal real, CPF, matrícula, senha ou token entra neste repositório, no código, nos testes ou nos logs.

Em produção, o acesso será por autenticação real; `conta_id` é exclusivo da demonstração.

**Lote 18 — Cartilha integrada.** A branch `lote-18-cartilha` parte de `3b7b750`. Os 14 blocos do FORM 1, os FORMs 2 a 4 e o dashboard abrem tópicos da REV30.24 candidata em outra aba. A chave CART permanece estável e o link mostra o nome do tópico. A REV30.13 continua disponível para as referências históricas do FORM 1.

Para reproduzir a instalação, obtenha pelo canal institucional o pacote da Cartilha e coloque os arquivos abaixo na cópia de trabalho. Confira os hashes do anexo ao termo de transferência.

- Cartilha atual em `documentos_locais/cartilha/CARTILHA_LGPD_REV30_24_CANDIDATA_2026-11-27.docx`.
- Catálogo da Cartilha em `app/catalogos/topicos_cartilha.json`.
- Cartilha histórica em `documentos_locais/cartilha/CARTILHA_LGPD_HORTOLANDIA_REV30_13_MARCO_03-11-2026.docx`.

A consulta está disponível no ambiente local, dentro das permissões da tela de origem. Os documentos e o catálogo ficam fora do Git. O anexo local lista telas, chaves e resultados de resolução. A vistoria visual e o aceite institucional são etapas posteriores.

**Lote 17 — correções da primeira metade da vistoria.** A branch `lote-17-vistoria-8020` parte de `e7e347f`. O painel do DPO e a Central usam a tarefa vigente dos FORMs 3 e 4. A faixa de sessão identifica o servidor fictício e seu papel. A navegação dos blocos usa uma moldura compartilhada. Os ajustes também cobrem mensagens de recusa, nota residual, datas em horário de Brasília, condicionais e lacunas.

No complemento G9 a G13, a reavaliação abre uma rodada editável com os blocos a revisar. O FORM 4 exige título de até 80 caracteres ao registrar o plano, com alternativa abreviada da F4-4.3 nas providências antigas. No bloco 16 do FORM 3, lacunas com a mesma sugestão começam agrupadas. A Secretaria pode separar ou juntar itens. Cada lacuna mantém seu vínculo, e repetir o encaminhamento do grupo reaproveita a providência existente.

Os grupos G1 a G16 ficam nesta branch para vistoria futura. A porta 8020 segue vinculada ao Lote 16.

O complemento final ajusta a leitura do dashboard e verifica as ligações para a Cartilha instalada. A referência para a bateria da entrega e a justificativa de cada caso estão em [Falhas conhecidas do Lote 17](FALHAS_CONHECIDAS.md).

**Verificação do complemento G9 a G13.** Bateria completa única de 1.344 casos. A primeira passagem registrou 1.292 aprovações, 51 falhas e um caso ignorado. Após três retestes aprovados, o resultado consolidado é de 1.295 aprovações, as mesmas 48 falhas antigas e um caso ignorado.

**Verificação do Lote 17.** Bateria integral única com 1.337 casos identificáveis no XML do pytest. Na primeira passagem, 1.283 aprovações, 53 falhas e um caso ignorado. Cinco divergências em relação à base do Lote 16 tiveram reteste aprovado. O resultado consolidado é de 1.288 aprovações, as mesmas 48 falhas antigas e um caso ignorado. A justificativa da triagem voltou a ficar antes do botão de confirmação. A validação responsiva em tela continua pendente.

**Lote 16-B — fechamento em 27/11/2026, branch `lote-16-pente-fino`:** A8, A9, A3 e A7 já entregues; esta rodada completa A11.3–7, A4 restante, A6 e A12, com ressalvas, e aplica parte dos ajustes editoriais da Parte B. O controlador é fixo; o encerramento justificado mantém instrumentos somente para leitura; os destinos do FORM 2 produzem efeito apenas na conclusão da análise. Sem merge no `main`.

Verificação: uma bateria integral de 1.331 casos, seguida de retestes direcionados e um teste adicional. Consolidado de **1.332 casos: 1.283 aprovados, as mesmas 48 falhas antigas e um ignorado**, sem falhas novas remanescentes. São 16 testes novos nesta rodada. Não representa segunda execução integral nem aceite visual.

Ponto de corte: Parte B ainda tem C72b, C82a, C85d/e, C91b e C99/C104 pendentes; C79 e C83a estão parciais. A12 preserva integralmente o JSON autorizado; links da nova Cartilha sem destino instalado ficam pendentes. Relatório detalhado e evidências ficam no pacote local `entrega-lgpd-lote16b-final-20261126`, fora do Git.

A 8018 e sua cópia permanecem intactas. O pacote prepara a 8020 em pasta exclusiva do commit final e cria uma nova cópia da base da 8018 somente quando o usuário executar o preparador no PowerShell. Nenhuma porta foi ativada, nenhuma cópia criada e nenhuma migração executada neste fechamento.

As entradas abaixo documentam cortes anteriores; o estado corrente é o fechamento acima.

**Lote 16-B — A8, 26/11/2026:** o painel do DPO separa consultas aguardando orientação, orientações aguardando resposta do AAL e histórico respondido. A mesma função de domínio seleciona consultas pendentes para o painel e a fila DPO da Operação; manifestações de ofício não geram espera pelo DPO. A consulta exibe respostas por extenso, agrupadas por bloco, a partir do catálogo instalado. Ponto de corte após A8: A9 e demais itens do 16-B continuam pendentes. Sem ativação na 8018 e sem porta nova; publicação somente da branch.

Verificação do A8: 22 testes direcionados aprovados, incluindo três novos. A única bateria integral resultou em 1.243 aprovados, 50 falhas e um ignorado. Duas diferenças foram tratadas: expectativa do novo texto de temporalidade e preservação, no painel DPO, do aviso de designação pendente da DA-51. Cinco retestes dirigidos passaram. Consolidado: 1.294 casos, 1.245 aprovados, as mesmas 48 falhas antigas e um ignorado; não representa segunda execução integral. Vistoria visual pendente. Parte C apenas acrescentada ao backlog.

**Lote 16-A — fechamento em 26/11/2026, branch `lote-16-pente-fino`:** implementados A1, A2, A11.1, A10, A5, A4 (1/4/5/6), A11.2 e textos do item 8. Ponto de corte antes do 16-B, que permanece pendente. Bateria integral executada uma vez; depois, retestes dirigidos às divergências e aos testes novos. Resultado consolidado: 1.291 casos, 1.242 aprovados, 48 falhas antigas e um ignorado. Última rodada dirigida: 80 testes aprovados (48 casos corrigidos e 32 do Lote 16, incluindo a proteção histórica). Parte 0: cinco testes novos, também aprovados. Não equivale a uma segunda bateria integral nem a aceite em tela.

A vistoria 8018 usa cópia própria e pasta exclusiva fixada em commit. Não houve migração nem alteração da 8017. A leitura de origens REV22 históricas usa o catálogo correspondente, validado pelo lacre, sem reescrever snapshots. Os arquivos históricos privados e a Cartilha continuam somente no pacote local. Publicação da branch sem merge no `main`.

**Parte 0 antes do Lote 16-A — 26/11/2026:** montagem local da Cartilha validada por `scripts/preparar_cartilha_entrega.py` (documento privado, fora do Git, hash e 14 destinos conferidos). Orientações de FORM 1 confirmado, cartões por permissão e avisos abaixo da pergunta de origem ajustados. Sete testes direcionados aprovados. Parte incorporada à entrega conjunta do Lote 16-A, em branch própria e vistoria isolada na porta 8018.

**Lote 15-C — 26/11/2026:** consulta de Registros com estrutura anterior do FORM 1 preserva o conteúdo e apresenta aviso; acesso ao dashboard não é concedido somente pelo papel de ARP, e a fila pessoal do AAL considera o próprio responsável. Links de preenchimento abrem os blocos; cartões, orientações e referências de pendências foram simplificados. Validado com testes direcionados; bateria integral reservada para antes do Lote 16 e do congelamento. Entrega separada, sem ativação automática na 8017.

**Correção C199/C200 — 26/11/2026:** restaurado o seletor do item na abertura do Registro: visível e desativado antes da escolha do tipo, habilitado com os itens aplicáveis depois da escolha. Corrigida a estrutura HTML do aviso de duplicidade e restaurada a indicação dos campos faltantes. Cinco testes direcionados aprovados; interação conferida em navegador com HTML renderizado e dados fictícios. Não altera permissões, dashboard nem ativa automaticamente a entrega na vistoria.

**Atualização demonstrativa — 20/11/2026, Lote 12-F:** o AAL pode concluir a etapa de análise do FORM 2 sem homologação jurídica e mantendo separados os encaminhamentos. FORMs 3 e 4 possuem fluxo demonstrativo: avaliação conjunta, decisão, plano, execução, verificação independente e aprendizagem. Conclusões e planos aprovados ficam protegidos; revisões preservam o histórico. R17 é cobrada por etapa, nunca no salvamento parcial. Competências continuam em deliberação; não se autoriza produção. A entrega na branch não altera automaticamente o servidor de vistoria nem representa merge no `main`.

## Dashboard demonstrativo — Lote 13, 20/11/2026

Sete páginas de consulta em `/dashboard`: Abertura, Risco, Correção, Operação, Cobertura, Aprendizados e Circulação. Cada indicador abre a lista que o compõe. As consultas preservam as permissões do perfil, as notas conjuntas vigentes e os históricos, sem gravar no banco. Não expõem manifestações, referências de evidências ou nomes de pessoas; aprendizagens aparecem somente na versão autorizada.

Implementação em branch própria, baseada no Lote 12-F; aguarda vistoria e autorização de merge. A especificação vigente está em [DASHBOARD_ESPEC_FINAL_2026-11-20.md](docs/planejamento/DASHBOARD_ESPEC_FINAL_2026-11-20.md). Não inclui incidentes, percentuais de cobertura nem inferência de contratos. A massa dos casos 1 e 3 aguarda os textos fictícios aprovados; não foi carregada por suposição.

## Para quem está chegando — atualização de 14/11/2026

### Para que serve

A Prefeitura trata dados pessoais em muitos serviços, processos e atividades de suas Secretarias. A LGPD exige saber o que é tratado, para quê, com que fundamento, que riscos existem e o que está sendo feito a respeito. O sistema reúne esse trabalho em um **Registro LGPD** por objeto, com **Identificador LGPD** próprio, histórico preservado e responsável identificado em cada ato. Esta é uma prova de conceito: funciona somente com dados fictícios e não está autorizada para uso real.

### Os quatro FORMs

**FORM 1 — Levantamento do tratamento.** Descreve como o serviço, processo ou atividade funciona e quais dados utiliza. *Na demonstração:* funciona, da abertura do Registro à conferência interna da versão apresentada. A edição REV22 está implementada e testada. Em 14/11/2026, o ciclo de apresentação, devolução com justificativa, reapresentação e confirmação foi vistoriado em tela com o Registro fictício LGPD-2026-00005; a inspeção visual integral dos 14 blocos ainda deve ser confirmada.

**FORM 2 — Validação jurídica e institucional.** Analisa finalidade, necessidade, fundamento, compartilhamento e guarda a partir de uma versão identificada do FORM 1. *Na demonstração:* estão implementados e testados a fila da unidade, a assunção pelo AAL, a ciência ao DPO, as consultas a outras áreas, o pedido de complemento à origem e a consolidação. *Previsto:* a conclusão institucional, que depende da deliberação sobre obrigatoriedade e pendências impeditivas, além da homologação D11. As interpretações jurídicas cabem ao Jurídico; uma resposta salva no sistema não equivale a validação concluída.

**FORM 3 — Riscos, lacunas e controles.** Avalia cada risco, seus controles e o risco residual. *Previsto, não implementado.* Quem aceita o risco residual depende de deliberação institucional.

**FORM 4 — Providências e acompanhamento.** Acompanha ações, responsáveis, prazos, evidências e a verificação dos resultados. Recebe ações vindas do FORM 3 ou uma providência já conhecida diretamente do FORM 2. *Previsto, não implementado.*

### Quem participa

- **APA — Agente Público Autorizado:** abre o Registro da sua Secretaria, acompanha o ciclo, indica quem preenche e confere a versão apresentada por outra pessoa. Se o titular apresentou, o suplente habilitado confere; sem suplente, aguarda-se a definição de quem fará a conferência. Na unidade executora, indica e pode reatribuir o AAL, respeitando a habilitação e os impedimentos por pessoa.
- **ARP — Agente Responsável pelo Preenchimento:** preenche o levantamento do FORM 1 e o apresenta para conferência. Pode ser o próprio APA.
- **AAL — Agente de Análise de Legitimidade:** na unidade executora principal, assume o FORM 2, pede manifestações, avalia as respostas e consolida. Não pode ter apresentado nem confirmado a versão do FORM 1 em análise.
- **Áreas consultadas:** outras Secretarias, o Jurídico e a TI respondem ao que lhes foi perguntado, cada uma em participação própria. A manifestação jurídica é do Jurídico.
- **DPO — Encarregado de Dados:** recebe ciência do ingresso, orienta sobre proteção de dados e acompanha o conjunto em painel exclusivo, mediante designação formal registrada. Responde às consultas e pode se manifestar de ofício, de modo consultivo. Não substitui a decisão da autoridade competente. Não há substituto nem suplente do DPO. A designação do Encarregado depende de ato formal publicado no Diário Oficial; a documentação não presume substituição; o responsável pelo cadastro da designação em produção ainda será definido.

### Como o Registro caminha

Fluxo de referência: os encaminhamentos aos FORMs 3 e 4 e a conclusão institucional ainda não estão disponíveis na demonstração.

1. O APA abre o Registro escolhendo o objeto em um catálogo controlado. O sistema atribui o Identificador LGPD.
2. O ARP preenche o FORM 1 e apresenta a versão; o APA confere e confirma ou devolve para ajustes com justificativa. O ARP lê a justificativa no cartão do painel, na página do Registro e no topo do FORM 1, corrige e reapresenta. Cada versão apresentada fica preservada, e o histórico de apresentações reúne resultados e justificativas.
3. A primeira confirmação leva automaticamente o Registro à fila da unidade executora principal, sem comando adicional de encaminhamento, e o DPO recebe uma única ciência do ingresso.
   - Até a primeira assunção por um AAL, cada nova confirmação do APA atualiza a referência do FORM 2 e preserva o ingresso na fila e a ciência única ao DPO (P17). A partir da primeira assunção, a referência fica protegida, inclusive durante substituições. A comparação de versões, a escolha justificada pelo AAL fora de uma pendência e a consulta dessa decisão pela origem continuam previstas.
4. O AAL assume a participação e prepara a validação no FORM 2. Quando precisa, pede manifestações às áreas consultadas, que respondem.
5. **Retorno à origem**, quando falta informação: o AAL solicita complemento e a origem registra uma nova versão. Seguem três atos distintos: ① o APA confirma a nova versão; ② o AAL aceita ou rejeita a resposta; ③ o AAL decide qual versão vale, adotando a nova ou mantendo a anterior com justificativa. Se a mudança afetar manifestações já dadas, elas são reavaliadas. Um complemento de manifestação abre nova solicitação para a mesma unidade, sem repetir a ciência de ingresso ao DPO. Quando o complemento é dirigido ao DPO, há novo aviso de manifestação solicitada; na demonstração, os avisos ficam na caixa local de testes.
6. O AAL consolida e encaminha: ao FORM 3, se há risco a avaliar; ao FORM 4, se a ação já é conhecida; ou à conclusão, se não há necessidade de avaliação adicional de riscos ou de ações.
7. *Previsto:* no FORM 3, a gestão competente decide sobre o risco residual; se exigir ação, segue ao FORM 4, onde a ação é verificada e a gestão decide sobre prazo ou cancelamento.

Em todo o percurso, **o Identificador LGPD não muda**. Nova versão, nova participação ou novo FORM não criam outro Registro, e as versões anteriores permanecem no histórico.

### O que ainda falta

**Implementação**
- FORM 1 × FORM 2: aviso e comparação de versões na fila (P14), decisão do AAL sobre qual versão usar independentemente de pendência (P16) e consulta dessa decisão pelo ARP e pelo APA (P18).
- FORM 2: verificar e corrigir o comportamento relatado na revisão de código de 13/11/2026, em que editar uma solicitação já respondida reabre a pendência e oculta a resposta na tela; confirmar a cobertura e acrescentar, se ausente, teste próprio para "mantém a versão anterior"; avaliar avisos a outros papéis além do DPO; implementar a conclusão consolidada.
- FORM 3, FORM 4 e o dashboard integrado: não implementados.
- Envio real de e-mail: ativação e teste institucional pendentes com a TI. Na demonstração, manter avisos locais, sem SMTP; confirmar separadamente o agendamento do resumo periódico.

**Vistoria em tela**
- FORM 1 REV22, ciclo ARP/APA: vistoriado em 14/11/2026 (itens 1 a 4 do procedimento de aceite manual da conferência interna). Falta o item 5: APA igual ao ARP, tela estreita e navegação somente por teclado.
- FORM 1 REV22, 14 blocos: confirmar.
- FORM 2 de ponta a ponta (T01–T10): vistoria pendente. A atualização automática da referência do 00005 foi conferida no banco da demonstração antes da primeira assunção. A apresentação dos novos textos da P13 ainda aguarda reconferência visual.
- Impressão e PDF: não verificados.

**Decisões institucionais**
- Homologação D11 dos controles jurídicos e instituição formal da atribuição de AAL.
- Se o APA que preencheu o FORM 1 pode confirmar a própria apresentação.
- Quem aceita o risco residual, quem verifica as ações e quem autoriza prazo ou cancelamento.
- Perfis de acesso do dashboard.

### Onde buscar orientação

- **Cartilha LGPD REV30.20** (candidata, 14/11/2026; a REV30.20 alinha as seções 3.1, 5.4 e 5.5 e o glossário do ciclo do FORM 1 ao encaminhamento automático e à devolução com motivo visível): orienta os servidores. A **palestra v16.12 candidata** (14/11/2026) registra o ingresso automático no fluxo do slide 28. As seções 5.4, "Os quatro FORMs, bloco a bloco", e 5.5, "Um caso do começo ao fim", seguem o percurso acima.
- **Documento-Mestre REV22.0 v9:** referência das perguntas e regras dos quatro FORMs. Ambos são internos, mantidos fora do GitHub; solicite-os ao Encarregado de Dados.
- Neste repositório: [glossário de papéis](docs/contexto/glossary.md), [Filas do FORM 2](docs/arquitetura/FILAS_FORM2_REV22.md), [Mapa do M1a](docs/arquitetura/MAPA_M1a.md) e [backlog](docs/planejamento/BACKLOG_AJUSTES_POC_AMPLIADA.md).

Esta atualização é documental: não acrescenta implementação nem execução de testes. Os resultados técnicos permanecem nos registros datados abaixo.

As seções seguintes conservam a situação detalhada, o histórico dos incrementos, os testes e a instalação.

## Os quatro FORMs e o dashboard — situação em 11/11/2026

Os quatro instrumentos integram o mesmo Registro e conservam o **Identificador LGPD** durante o ciclo. Cada participação, versão, risco e ação deve manter sua própria rastreabilidade, sem criar outro processo apenas porque mudou o formulário ou o responsável. O desenho completo abaixo não significa que todos os instrumentos já estejam implementados.

| Instrumento | Finalidade | Atuação prevista | Situação e próxima entrega |
|---|---|---|---|
| **FORM 1 — Levantamento do tratamento** | Registrar como o processo, atividade ou serviço funciona e quais dados utiliza. | O APA pode preencher ou designar um ARP autorizado; o ARP apresenta e o APA realiza a conferência interna. | Fluxo demonstrativo implementado. Edição candidata REV22 implementada e testada; faltam inspeção visual integral dos 14 blocos e consolidação das orientações APA/ARP antes da apresentação dessa edição. |
| **FORM 2 — Validação jurídica e institucional** | Analisar finalidade, necessidade, fundamento, compartilhamento e guarda a partir de uma versão identificada do FORM 1. | AAL da unidade executora principal consolida; outras unidades, Jurídico e DPO atuam em participações próprias conforme autorização e demanda. Interpretações jurídicas dependem do Jurídico. | Filas, controles candidatos, complementação, consultas e conferência da consolidação implementados e testados na demonstração. Faltam fechamento funcional/visual integral, homologação D11 e deliberações de encerramento. Resposta salva não é validação concluída. |
| **FORM 3 — Riscos, lacunas e controles** | Avaliar cada risco, seus controles, risco residual e encaminhamentos. | A unidade fornece os fatos; a atuação avaliativa do DPO/Comitê e a autoridade que aceita o risco precisam ser delimitadas na proposta e deliberadas. | Instrumento ainda não implementado. Primeiro: consolidar os comentários recebidos, individualizar os riscos, harmonizar escalas e entregar novo caderno com tratamento de cada observação. |
| **FORM 4 — Providências e acompanhamento** | Acompanhar ações, responsáveis, prazos, evidências e verificação dos resultados. | Execução pela área responsável; verificador, autoridade de cancelamento e aceitação de risco ainda dependem de definição institucional. | Instrumento ainda não implementado. Primeiro: consolidar os comentários, identificar cada ação, prever histórico e harmonizar origens, prioridades e escalas com o FORM 3. |
| **Dashboard LGPD** | Permitir visão de cobertura, fluxo, pendências, riscos e providências, respeitando a visibilidade de cada papel. | Perfis e acesso ao detalhamento dependem da matriz institucional; administrar o sistema não concede leitura indiscriminada. | Dashboard completo ainda não implementado. Há painel demonstrativo do DPO; ele não equivale à proposta integrada de sete telas. |

### Como os instrumentos se conectam

No desenho candidato, o levantamento conferido do FORM 1 ingressa no FORM 2 pela fila institucional. A análise pode solicitar complementação à origem, preservando a versão anterior e o vínculo com a pendência. A consolidação reúne as manifestações pertinentes sob o mesmo Identificador LGPD.

Os encaminhamentos aos FORMs 3 e 4 ocorrem quando pertinentes: o FORM 3 trata a avaliação de riscos; o FORM 4 pode receber uma providência conhecida diretamente do FORM 2 ou uma ação resultante da avaliação de riscos, inclusive relacionada à elaboração ou revisão de RIPD. Esses encaminhamentos continuam como desenho candidato; a conferência demonstrativa atual não os executa. Mudanças relevantes exigem revisão dos instrumentos afetados e preservação do histórico.

A proposta de dashboard apresentada em 11/11/2026 contém sete telas: abertura com visão da Prefeitura; cobertura por Secretaria; circulação dos dados com indicador de contratos; operação; risco; correção; e aprendizados. Para apresentação, propõe-se uma tela de 1920 × 1080 por visão, sem rolagem e com um gráfico principal. O detalhamento dos processos abre ao selecionar um indicador. Na operação cotidiana, a lista do canvas de operação poderá ter rolagem. Trata-se de proposta de interface, ainda sujeita à análise dos indicadores, fontes e permissões; nenhuma dessas sete telas é declarada entregue por este registro.

### Estado, execução e documentação privada

**Implementado**, **testado**, **verificado visualmente** e **homologado** são estados distintos. As entradas datadas ao longo deste README conservam o histórico dos incrementos; esta síntese apresenta a situação dos quatro instrumentos nesta data. A bateria automatizada aprovada não substitui aceite humano, homologação jurídica ou autorização para uso real.

Para executar e testar, consultar [Instalação e execução](docs/operacao/INSTALACAO.md), [Estratégia de testes](docs/contexto/testing.md) e [Filas do FORM 2](docs/arquitetura/FILAS_FORM2_REV22.md). As limitações de reprodução da bateria sem insumos privados estão no final deste README, em **Pacote público de continuidade**. As entregas restantes são acompanhadas no [backlog](docs/planejamento/BACKLOG_AJUSTES_POC_AMPLIADA.md).

Este README público descreve finalidade, fluxo, responsabilidades propostas e estado da implementação. **Não publica o conteúdo integral das perguntas, alternativas, catálogos, Documentos-Mestres ou cadernos internos.** Esses materiais permanecem na documentação autorizada, fora do GitHub. Configurações locais e credenciais também não acompanham o repositório.

## Filas institucionais do FORM 2 — incremento demonstrativo REV22

A Central inclui acesso às filas por unidade e ao painel do DPO. A confirmação
interna do FORM 1 alimenta a fila demonstrativa e registra a ciência. O agente
autorizado assume sua participação, usa os controles disponíveis dos 14 blocos
e solicita manifestações próprias ao Jurídico, ao DPO ou a outra unidade.

O instalador, as contas fictícias, a migração, os limites e a configuração de
e-mail estão em [Filas do FORM 2 REV22](docs/arquitetura/FILAS_FORM2_REV22.md).
A ciência por e-mail é configurável. A entrega real exige SMTP e agendamento.
A conclusão institucional e os controles jurídicos continuam sujeitos à D11.
As seções históricas abaixo descrevem os incrementos anteriores.

## Consulta à preparação do FORM 2

O servidor seleciona um Registro autorizado e vê seu papel, o APA responsável, a versão histórica de origem e o último registro de autoria. O AAL designado pode retomar a anotação geral. Na unidade de guarda, os fatos são lidos segundo a edição da origem. O histórico integral e os detalhes de auditoria ficam disponíveis para consulta. A ausência do catálogo editorial local gera um aviso e mantém a anotação disponível. Respostas individualizadas da Etapa 1 ainda dependem de aprovação de contrato.

## Contexto institucional

Este trabalho é desenvolvido para a **Prefeitura Municipal de Hortolândia**, no âmbito da **Secretaria de Planejamento Urbano e Gestão Estratégica**. As referências institucionais de reporte são **Andreia Missio**, Secretária Adjunta, e **Eduardo Marchetti Francisco**, Secretário Municipal.

Toda apresentação institucional derivada deste projeto deve utilizar o **brasão da Prefeitura Municipal de Hortolândia**, seguindo a identidade já adotada na Cartilha LGPD. Materiais de outras administrações públicas podem aparecer como fontes ou referências históricas, mas não substituem a identidade visual de Hortolândia.

### Identidade visual da aplicação — FORMS01_06

O cabeçalho compartilhado `app/paginas/_cabecalho_institucional.html`, incluído pelo template base, apresenta o brasão ao lado de **Prefeitura Municipal de Hortolândia** e **Sistema Municipal de Governança LGPD**. Abrange os painéis dos perfis existentes, abertura, preenchimento/consulta do Registro, pré-validação, conferência de versões históricas, ajuda local e páginas de erro. Os títulos das páginas e a navegação entre blocos permanecem na área de conteúdo; o aviso de ambiente demonstrativo continua explícito.

Recurso: `app/estaticos/imagens/brasao-hortolandia.png`, PNG oficial de 591 × 591 pixels, obtido em **06/11/2026** pelo link de download da [página Nossa Cidade da Prefeitura](https://www.hortolandia.sp.gov.br/nossa-cidade/): [arquivo oficial](https://www.hortolandia.sp.gov.br/arquivos/BANDEIRA%20E%20BRAS%C3%83O/Brasao_Hortolandia.png). Utilizou-se o PNG original, sem conversão dos formatos AI/CDR/PDF oferecidos e sem redesenho, recorte ou alteração de cores/proporções. SHA-256: `ee5f7faec20ebc645c13c6cd28bfa97e5193034e69143dcf1ff6c9c7606f52be`. O navegador carrega a cópia local, sem depender do site externo.

Apresentação: 64 px em telas largas e 48 px até 800 px, texto alternativo e dimensões explícitas; sem novos controles de foco ou mudanças de rolagem. O CSS de impressão mantém o símbolo e usa fundo branco no cabeçalho; impressão/PDF **não verificados visualmente**. O componente poderá ser reutilizado pelos futuros FORMs, sem implementá-los nesta entrega.

Verificação em 06/11/2026: **94 testes aprovados** na regressão selecionada, incluindo 11 novos testes do cabeçalho; um aviso preexistente Starlette/AnyIO. Inspeção real do cabeçalho em navegador, exclusivamente com dados fictícios na base de teste: painéis APA/ARP, larguras efetivas de 1821 e 400 px, abertura e consulta de versão apresentada; foco por Tab preservado no painel. Capturas e alcance no [registro FORMS01_06 do backlog](docs/planejamento/BACKLOG_AJUSTES_POC_AMPLIADA.md#instrução_forms01_06--identidade-institucional--06112026). Essa inspeção focalizada não substitui o aceite humano nem encerra as pendências visuais das extensões da rodada FORMS01_05. Nenhuma alteração de contratos, permissões, banco demonstrativo ou regras; submissão institucional continua bloqueada.

## Percurso demonstrativo em 7 de novembro de 2026

**Central de Acesso → Painel de Registros → Registro LGPD → instrumento autorizado.** A PoC simula a identidade individual. A Central reconhece os vínculos vigentes com Secretarias e identifica o APA titular ou substituto em exercício. Com um vínculo, a Secretaria acompanha a abertura. Com vários, o servidor escolhe entre os autorizados. No ensaio, Alfa acessa Planejamento e Gama acessa Finanças. Zero Registros disponíveis informa o alcance daquela consulta.

O APA seleciona um serviço, processo ou atividade do catálogo controlado, identifica o contexto de atuação e confirma os canais utilizados pelo objeto. Também pode declarar expressamente que nenhum se aplica ou que precisa confirmá-los. As opções do catálogo não constituem declaração. Apenas a confirmação final cria o Registro. A finalidade do tratamento é descrita no FORM 1. Um atendimento, telefonema ou protocolo individual fica no sistema de origem.

O APA acompanha administrativamente o Registro e pode assumir o preenchimento do FORM 1 ou designar um ARP autorizado. A conferência interna identifica a apresentação preservada. A pré-validação é consultiva e a submissão institucional permanece bloqueada. A habilitação do SAA para acessar dados pessoais no exercício de suas atribuições não lhe atribui edição, aprovação ou decisão no sistema.

No FORM 2 demonstrativo, o **AAL — Agente de Análise de Legitimidade** prepara a análise a partir de uma versão factual do FORM 1. A política `F2-DEMO-05-v1` exige habilitação individual vigente por Registro e finalidade. O APA em exercício autorizado a acompanhar seleciona a origem e designa o AAL previamente habilitado. Como AAL, a pessoa consulta somente as origens das preparações que lhe foram atribuídas e edita o respectivo rascunho. O servidor verifica essas autorizações. Cada preparação conserva autoria, histórico e vínculo com o snapshot identificado e lacrado.

A denominação AAL foi aprovada no desenho funcional da PoC. Sua instituição como atribuição administrativa municipal depende de validação e ato competente. As atribuições previstas, os limites e a correspondência com os nomes históricos estão na [decisão AAL_01](docs/arquitetura/DECISAO_AAL_01_FORM2.md) e no [glossário de papéis](docs/contexto/glossary.md).

Na futura análise de legitimidade, cabe ao Jurídico habilitado a manifestação jurídica, ao DPO a orientação de proteção de dados e à TI o subsídio técnico. A autoridade administrativa decide conforme a competência formal. GOV-09 distingue direitos do titular, incidentes e outros expedientes da ANPD. A proposta de assinatura conjunta depende de ato competente. GOV-10 distingue o acesso simplificado imediato e a declaração completa em até 15 dias (LGPD, art. 19), os procedimentos próprios da LAI e do habeas data e a comunicação de incidentes regulamentada pela ANPD. A definição do prazo depende do objeto, da norma aplicável e, no Poder Público, do art. 23, § 3º, da LGPD.

O Dashboard LGPD é uma visão gerencial planejada. A Administração Central da TI é uma área técnica planejada para as 18 Secretarias, com controle de contas e vínculos, disponibilidade, integridade, auditoria e backups. O desenho prevê autenticação individual reforçada, preferencialmente com múltiplos fatores, e autorização específica para conteúdos e operações privilegiadas.

## Por onde começar

| Se você quer… | Vá para |
|---|---|
| Entender o que é o sistema e de onde vem | as seções logo abaixo ("De onde vem", "O que é") |
| Ver, em 5 minutos, como um Registro anda no M1a | [Mapa do M1a](docs/arquitetura/MAPA_M1a.md) |
| Saber o que já funciona e o que falta | [O que já funciona](#o-que-já-funciona) e [Próximos passos](#próximos-passos) |
| Acompanhar a primeira avaliação funcional do FORM 1 e os ajustes pendentes | [Backlog consolidado da PoC ampliada](docs/planejamento/BACKLOG_AJUSTES_POC_AMPLIADA.md) |
| Montar o ambiente e rodar os testes | [Instalação e execução](docs/operacao/INSTALACAO.md) |
| Entender as camadas do código | [Arquitetura](docs/arquitetura/ARQUITETURA_POC.md) |
| Dar contexto rápido a uma IA antes de uma tarefa | [Pacote de contexto](docs/contexto/context.md) e [instruções para agentes](AGENTS.md) |


## De onde vem este sistema

O sistema nasce do programa de proteção de dados pessoais da Prefeitura. Dois conjuntos de documentos o sustentam, cada um com um papel:

```mermaid
%% wide
flowchart TB
    L["LGPD e atos municipais<br/>(Comitê, Encarregado de Dados)"] --> C
    L --> S
    C["📗 <b>Cartilha LGPD</b><br/>orienta os <b>servidores</b>:<br/>o que fazer no dia a dia"]
    S["📘 <b>Série SAD</b><br/>especifica o <b>sistema</b>:<br/>como ele apoia esse trabalho"]
    C -. mesma linguagem e mesmos conceitos .- S
    S --> POC
    subgraph POC["🧪 Prova de Conceito — sempre com dados fictícios"]
        direction LR
        P["<b>PoC nuclear</b> (M1a)<br/>prova que o desenho funciona"] -- "após o aceite do M1a" --> A["<b>PoC ampliada</b> (M1b, M2, M3A)<br/>prova que o desenho resiste<br/>às situações difíceis"]
    end
    style C fill:#1e4d2b,stroke:#5cb85c,color:#fff
    style S fill:#1e3a5f,stroke:#5b9bd5,color:#fff
    style POC fill:#4d3d1e,stroke:#d4a017,color:#fff
```

- **Cartilha LGPD** — orienta os servidores sobre o tratamento de dados pessoais: conceitos, responsabilidades, a quem recorrer. É o ponto de partida para entender o *porquê* do sistema.
- **Série SAD** — especifica o sistema que apoia esse trabalho: requisitos, papéis, workflow, dados, segurança e decisões de arquitetura.
- **PoC nuclear e PoC ampliada** — verificam, sempre com dados fictícios, se o desenho dos SADs funciona (nuclear, marco M1a) e se resiste às situações difíceis da administração (ampliada, marcos M1b, M2 e M3A). O aceite da nuclear é condição necessária, mas a ampliada só começa após decisão expressa própria.

A documentação técnica publicável é disponibilizada neste repositório. A Cartilha interna, os Documentos-Mestres e os derivados privados permanecem fora do GitHub; eventual publicação exige autorização institucional específica.

## Quem faz o quê

```mermaid
flowchart LR
    subgraph ENC["👤 Encarregado de Dados"]
        C["📗 Cartilha LGPD<br/>elabora e mantém"]
        S["📘 Série SAD<br/>elabora e mantém"]
        N["🧪 PoC nuclear<br/>constrói e valida"]
        A["🧪 PoC ampliada<br/>constrói e valida<br/>(com acompanhamento da TI)"]
    end
    subgraph TI["🏛️ Equipe designada (em regra, a TI)"]
        P["🚦 Piloto<br/>constrói e opera"]
        O["⚙️ Operação<br/>mantém e evolui"]
    end
    N --> A -->|"termo de recebimento"| P --> O
    style ENC fill:#1e3a5f,stroke:#5b9bd5,color:#fff
    style TI fill:#4d3d1e,stroke:#d4a017,color:#fff
```

| Etapa | Responsável | Papel do Encarregado |
|---|---|---|
| Cartilha LGPD e série SAD | Encarregado de Dados | Elabora e mantém |
| PoC nuclear | Encarregado de Dados (operador da PoC) | Constrói e valida |
| PoC ampliada | Encarregado de Dados, com acompanhamento da TI | Constrói e valida |
| Piloto | Equipe formalmente designada (em regra, a TI) | Governança de proteção de dados |
| Operação | Equipe designada e unidades usuárias | Orientação e acompanhamento (atribuições legais do Encarregado) |

A passagem do bastão é formalizada por **termo de recebimento**, com o Relatório de Encerramento e Transferência Técnica (SAD 09, seção 37). A equipe do Piloto pode adotar outra tecnologia, desde que a nova implementação seja aprovada nos testes de aceite da PoC.

## O que é

Prova de conceito do sistema que vai apoiar a gestão de processos, atividades e serviços da Prefeitura que tratam dados pessoais, em conformidade com a LGPD. A arquitetura está descrita na série de documentos **SAD** (Solution Architecture Document); esta PoC verifica se o desenho funciona na prática.

A validação acontece em três camadas (SAD 09):

```mermaid
flowchart LR
    N["PoC nuclear<br/><b>o desenho funciona?</b><br/>dados fictícios"] --> A["PoC ampliada<br/><b>resiste às situações difíceis?</b><br/>dados fictícios"]
    A --> P["Piloto<br/><b>a Prefeitura consegue operar?</b><br/>autorização própria"]
    style N fill:#1e4d2b,stroke:#5cb85c,color:#fff
    style A fill:#1e3a5f,stroke:#5b9bd5,color:#fff
    style P fill:#4d3d1e,stroke:#d4a017,color:#fff
```

**A PoC nuclear M1a foi aceita pelo Encarregado de Dados em 22/10/2026.** A apresentação e a transferência técnica à T.I. permanecem pendentes. Em 24/10/2026 houve decisão expressa para iniciar a PoC ampliada por incrementos, começando pelo catálogo REV13, pela identificação do ARP e pela estrutura visual do FORM 1 integral. Isso não altera retroativamente o M1a.

#### PoC nuclear × PoC ampliada

As duas camadas usam dados fictícios e são construídas pelo Encarregado de Dados; a diferença está no que cada uma precisa provar (SAD 09, seção 4A):

| | PoC nuclear | PoC ampliada |
|---|---|---|
| Pergunta | O desenho funciona? | O desenho resiste às situações difíceis? |
| Marcos (SAD 09) | M1a | M1b, M2 e M3A, cada um iniciado após o aceite do anterior |
| Escopo | Registro, FORM 1 sintético simplificado, versão, submissão, análise com segregação de funções, devolução com pendência, validação, conclusão, pendência intersecretarial, livro de atos com cadeia de hash e reconstrução da trilha | Suspensão e retomada, cancelamento com efeito nas pendências, reabertura com novo ciclo, continuidade institucional (ausência, saída, troca de chefia), participação por unidade, backup e restauração; FORM 1 integral de ponta a ponta |
| Cenários do SAD 04 | Cerca de 15 (A1 a A4, A9 a A12, A14, A15, A28 a A30) | Cerca de 16 novos, mais a reexecução de todos os da nuclear com o FORM 1 real |
| Dependências externas | Nenhuma além da autorização para implementar | Contrato integral do FORM 1 e envelope de ingestão (SAD09-05 e 01); decisão SAD09-10 |
| Entregáveis | Código, testes de aceite, evidências e diário | Também o relatório de validação e o Relatório de Encerramento e Transferência Técnica (SAD 09, seção 37) |
| Participação da TI | Recebe informação | Acompanha a construção |

A PoC ampliada exige mais trabalho: são três marcos em sequência, as situações difíceis mexem em várias peças ao mesmo tempo, e parte das condições depende de decisões institucionais. Em compensação, ela não começa do zero: reaproveita o chassi da nuclear (livro de atos, pedido idempotente, barreiras e auditoria), e cada ato novo segue o mesmo molde.

**Evolução do escopo.** O primeiro marco concentrou-se no FORM 1 Integral. A autorização posterior para o FORM 2 abrange apenas a preparação demonstrativa. FORMs 3 e 4, indicadores gerenciais e operação institucional dependem de marcos próprios.

## Como os Registros são organizados

Cada **Registro LGPD** documenta um **tratamento de dados pessoais**. Serviços, processos e atividades são os **objetos** que os Registros descrevem; os **canais** de atendimento formam uma dimensão à parte (veja adiante):

| Objeto | O que é | Pergunta-teste | Exemplo |
|---|---|---|---|
| 🟦 **Serviço** | O que o cidadão recebe | "O cidadão pede isso?" | 2ª via do IPTU |
| 🟩 **Processo** | A sequência de etapas que produz um resultado, muitas vezes passando por várias unidades | "Tem começo, meio e fim?" | Lançamento e cobrança do IPTU |
| 🟪 **Atividade** | Uma etapa dentro de um processo | "É um pedaço de algo maior?" | Cálculo do valor venal |

### Granularidade do objeto principal

**Regra conceitual.** Serviço, Processo e Atividade são três classificações independentes para o objeto principal de um Registro LGPD. Um Serviço pode abranger vários Processos e Atividades, mas essa relação é opcional: não existe obrigação de decompor formalmente todo Serviço nem de criar um Registro para cada etapa interna. Processos e Atividades também podem existir de forma autônoma e ser escolhidos como objeto principal quando esse for o recorte adequado do tratamento.

O **APA** caracteriza o objeto principal e abre o Registro. O **ARP** descreve como o tratamento ocorre na prática, sem precisar enumerar formalmente todos os Processos e Atividades internos. Se uma parte possuir tratamento efetivamente autônomo — considerando finalidade, dados, titulares, agentes, sistemas, compartilhamentos e riscos — a governança poderá avaliar a criação de Registro próprio. O inventário contempla somente objetos que realizam tratamento de dados pessoais e registra categorias e fluxos; não cadastra cidadãos atendidos nem seus dados individuais.

**Exemplo ilustrativo — Secretaria de Cultura.** Um Serviço fictício de participação em atividade cultural pode compreender inscrição, matrícula e conferência documental. Se essas etapas integrarem o mesmo tratamento, poderão ser descritas em um único Registro do Serviço, sem três decomposições ou Registros obrigatórios. Uma etapa somente justificará Registro próprio quando a avaliação demonstrar tratamento autônomo.

**Estado da PoC.** O APA já pode selecionar o objeto e confirmar nenhum, um ou vários canais habituais durante a abertura; isso não multiplica Registros. A pergunta `2.1` do FORM 1 integral recupera esse retrato histórico em modo de consulta para o ARP, distinguindo canais confirmados, ausência expressamente confirmada e Registro antigo sem confirmação. As perguntas `OUV.1` a `OUV.4` e `ESIC.1` a `ESIC.2` são apresentadas de forma independente quando o retrato contém, respectivamente, um canal classificado como Ouvidoria ou e-SIC. O ARP descreve o tratamento no FORM 1 integral, cujos **Blocos 1 a 14 estão implementados como rascunho e acessíveis pelas quatro etapas de navegação**. Uma pré-validação consultiva usa a matriz versionada para listar campos obrigatórios ativos incompletos, condições inequivocamente inativas e regras ainda dependentes de governança, sem alterar respostas nem impedir o salvamento. A submissão integral permanece desabilitada. Esta descrição do estado executável não transforma as regras conceituais acima em decomposição automática.

**Identidade institucional na pré-validação.** A fonte simulada vigente fornece nome fictício, vínculo entre conta e pessoa, unidade, papel e vigência da designação. Ela não fornece cargo/função (`0.2`) nem e-mail institucional (`0.3`). Pela política restrita `POLITICA-F1-REV13-P0-8V-v1`, esses metadados permanecem somente leitura quando houver fonte institucional confiável, porém sua ausência não cria pendência nem bloqueia a pré-validação. Eles não são digitados livremente nem inventados pela PoC; matrícula, autoria e permissões permanecem independentes desses atributos.

### Canais: uma dimensão transversal

Serviços, processos e atividades formam a **estrutura operacional**: os serviços **são realizados por** processos (um serviço pode ser realizado por vários processos, e um processo pode realizar vários serviços), e os processos são compostos por atividades. A expressão "depende de" fica reservada para dependência efetiva (técnica, organizacional, informacional ou operacional). Os **canais** constituem uma **dimensão transversal de atendimento** e se associam diretamente a qualquer objeto do catálogo: um Serviço, Processo ou Atividade pode possuir nenhum, um ou vários canais habituais. Cada vínculo pertence somente ao objeto informado — não há herança automática entre eles — e não representa atendimento individual, cidadão, telefonema ou protocolo. A existência de vários canais não multiplica Registros LGPD. O canal somente possui Registro próprio quando realiza tratamento autônomo; como simples meio de acesso ou encaminhamento, permanece uma informação de apoio do tratamento inventariado.

```mermaid
flowchart TB
    subgraph OPE["⚙️ Catálogo operacional — o que se faz"]
        direction LR
        S["🟦 Serviço"] -- "é realizado por" --> P["🟩 Processo"] -- "compõe-se de" --> A["🟪 Atividades"]
    end
    subgraph CNL["🚪 Catálogo de canais — por onde o cidadão chega"]
        C1["Balcão · Portal · Telefone · Aplicativo · Totem"]
    end
    OPE <-. "atendido por / atende<br/>(muitos para muitos)" .-> CNL
    style OPE fill:#1e3a5f,stroke:#5b9bd5,color:#fff
    style CNL fill:#4d3d1e,stroke:#d4a017,color:#fff
```

#### Quando o canal ganha Registro próprio

```mermaid
flowchart LR
    Q{"O canal realiza<br/>tratamento próprio?"}
    Q -- "não" --> N["Não tem Registro próprio<br/>aparece como APOIO<br/>nos Registros dos serviços"]
    Q -- "sim" --> S["Tem Registro próprio,<br/>em que é PRINCIPAL;<br/>continua como APOIO<br/>nos Registros dos serviços"]
    style N fill:#2b2b2b,stroke:#888,color:#fff
    style S fill:#4d3d1e,stroke:#d4a017,color:#fff
```

São exemplos de tratamento próprio do canal: gestão de senhas e filas; agendamento; cadastro prévio; gravação de chamadas; videomonitoramento; identificação do atendente e do cidadão; armazenamento temporário em sistema próprio; geração de protocolo transversal. **O simples recebimento e encaminhamento de documentos do serviço não caracteriza, por si só, tratamento autônomo do canal.**

#### Exemplo: separar o que é do canal e o que é do serviço

| | Registro C — Gestão do balcão | Registro A — Atendimento tributário (2ª via do IPTU) |
|---|---|---|
| Descreve | Só o tratamento comum e autônomo do canal | O tratamento do serviço |
| Finalidade | Organizar o atendimento | Emitir a segunda via |
| Dados | Nome, senha, horário e guichê | Inscrição imobiliária e dados do contribuinte |
| Retenção | Histórico da fila por determinado período | Conforme o serviço |
| Sistema | Gerenciador de atendimento | Sistema tributário |
| Balcão de atendimento | **PRINCIPAL** | **APOIO** (canal utilizado) |

Mesmo que o servidor do balcão visualize os dados do IPTU, esse tratamento pertence ao serviço: o Registro do canal contém apenas o que o próprio canal faz com os dados.

### O que é o catálogo

O **catálogo operacional** é a lista oficial dos serviços, processos e atividades da Prefeitura que tratam, ou podem tratar, dados pessoais; o **catálogo de canais** lista as portas de atendimento. Cada item tem um **identificador canônico**: é por ele, e não pelo nome digitado, que o sistema sabe se dois Registros falam da mesma coisa. Ao lado deles existem o **catálogo de contextos de atuação**, para que o contexto também seja escolhido, e não digitado, e o **catálogo de bases e conjuntos de dados** (veja adiante).

```mermaid
%% wide
flowchart LR
    FON["📥 <b>Fontes de consulta</b><br/>Carta de Serviços<br/>Plano de Classificação<br/>levantamento junto<br/>às unidades"]
    CUR["⚖️ <b>Curadoria</b><br/>inclui, altera e<br/>desativa itens, sempre<br/>com justificativa<br/>e evento"]
    CAT["📚 <b>Catálogos</b><br/>operacional: serviço · processo · atividade<br/>de canais: balcão · portal · telefone…<br/>de bases e conjuntos de dados<br/>de contextos de atuação"]
    REG["📁 <b>Registros LGPD</b><br/>escolhem itens<br/>dos catálogos;<br/>não digitam objetos<br/>nem contextos"]
    FON --> CUR --> CAT --> REG
    style CUR fill:#4d3d1e,stroke:#d4a017,color:#fff
    style CAT fill:#1e3a5f,stroke:#5b9bd5,color:#fff
    style REG fill:#1e4d2b,stroke:#5cb85c,color:#fff
    style FON fill:#2b2b2b,stroke:#888,color:#fff
```

| Cada item do catálogo operacional tem | Exemplo (fictício) |
|---|---|
| Identificador canônico | `OBJ-SRV-001` |
| Tipo | serviço, processo ou atividade |
| Nome oficial | 2ª via do IPTU |
| Relações com outros itens | é realizado por *Lançamento e cobrança do IPTU*; atendido por *Balcão de atendimento* |
| Referência oficial, quando houver | item da Carta de Serviços ou classe do Plano de Classificação |
| Situação | ativo ou desativado — um item nunca é apagado |

**O que o catálogo não é:** não é uma cópia importada da Carta de Serviços (que continua sendo referência de consulta, SAD 05, 13.4); não é preenchido livremente pelo Agente na hora de criar o Registro; e não contém dados pessoais.

#### Como o catálogo real poderá ser formado

A Carta de Serviços e o portal municipal fornecem uma primeira relação de **serviços**. Os FORMs devolvidos pelas Secretarias revelarão também os **processos e atividades** realmente executados. Em ambos os casos, o conteúdo recebido será apenas uma **proposta de item**: não entrará automaticamente no catálogo oficial.

```mermaid
flowchart LR
    CS["Carta de Serviços<br/>e portal municipal"] --> CAND["Itens candidatos"]
    FO["FORMs recebidos<br/>das Secretarias"] --> CAND
    CAND --> TRI["Curadoria<br/>confere o uso de dados pessoais<br/>tipo · Secretaria · duplicidade<br/>fonte e data de referência"]
    TRI -->|aprovado| CAT["Catálogo oficial<br/>identificador canônico"]
    TRI -->|ajustes| DEV["Devolver para<br/>complementação"]
    CAT --> REG["Novo Registro LGPD"]
```

A curadoria deverá ligar cada item a uma ou mais Secretarias, registrar qual delas é responsável e quais apenas participam, normalizar nomes equivalentes e impedir duplicidades. Só interessam ao catálogo LGPD os serviços, processos e atividades que tratem dados pessoais; o sistema não pretende inventariar toda a Prefeitura.

#### O que foi aproveitado dos inventários existentes

A **Cartilha e seus quatro FORMs** orientam o método. A PoC nuclear exercita o FORM 1 sintético. Na PoC ampliada, o FORM 1 Integral e a preparação demonstrativa do FORM 2 utilizam o mesmo Registro LGPD.

Os inventários e relatórios preenchidos a partir do modelo de referência servem como **apoio**: oferecem exemplos, vocabulário e situações reais para verificar se o FORM 1 faz as perguntas adequadas. Eles não substituem a Cartilha, não definem novos campos e não são importados automaticamente. Quando revelarem agrupamentos recorrentes — como formação cultural, biblioteca, fiscalização ou gestão de pessoas — esses agrupamentos poderão ser usados como **candidatos ao campo Contexto de atuação**, sempre sujeitos à curadoria.

```mermaid
flowchart LR
    C["Cartilha LGPD"] --> F["FORMs 1, 2, 3 e 4"]
    F --> N["PoC nuclear<br/>FORM 1 sintético"]
    F --> A["PoC ampliada<br/>FORM 1 Integral e preparação do FORM 2"]
    F --> P["Planejados<br/>FORM 3 e FORM 4"]
    I["Inventários e relatórios"] -. "apoio e contextos candidatos" .-> F
```

### Diretriz conceitual — Integração e disponibilidade dos FORMS 1 a 4

Os quatro FORMS permanecem instrumentos distintos e complementares de um **único conjunto de análise e governança LGPD** referente a determinado serviço, processo ou atividade. O conjunto possui um Identificador LGPD único, compartilhado pelos quatro instrumentos; essa integração futura não transforma os FORMS em um formulário único nem altera a estrutura funcional definida pela Cartilha.

| Instrumento | Função no conjunto |
|---|---|
| FORM 1 — Levantamento factual | Identificar e descrever como ocorre o tratamento de dados pessoais. |
| FORM 2 — Análise de legitimidade | Preparação demonstrativa disponível. Manifestação jurídica e decisão institucional dependem de competência formal. |
| FORM 3 — Avaliação de riscos | Identificar e avaliar riscos, impactos e controles. |
| FORM 4 — Plano de ação | Registrar medidas de adequação, responsáveis, prazos, acompanhamento e evidências. |

O Registro LGPD é aberto por um **Agente Público Autorizado**. Esse agente pode preencher o FORM 1 ou permitir que outro agente devidamente autorizado o faça. A abertura não atribui automaticamente o preenchimento dos demais FORMS; os FORMS 2, 3 e 4 poderão envolver agentes diferentes, conforme competências e autorizações institucionais ainda a definir.

A sequência abaixo descreve o desenho institucional futuro. No ensaio atual, uma versão técnica lacrada e as autorizações individuais permitem a preparação do FORM 2, mesmo com a submissão institucional bloqueada.

1. o FORM 1 fica disponível depois da abertura do Registro LGPD;
2. após a submissão válida do FORM 1, o FORM 2 é liberado para validação, sem atribuição automática a uma pessoa;
3. o FORM 3 é liberado quando as informações e validações do FORM 2 forem suficientes para a avaliação de riscos;
4. o FORM 4 fica disponível quando os FORMS 2 ou 3 identificarem medidas de adequação.

Excepcionalmente, uma providência identificada no FORM 2 poderá ser registrada no FORM 4 antes da conclusão integral do FORM 3, desde que haja justificativa, autorização competente e rastreabilidade.

A futura implementação deverá separar permissões de abertura, preenchimento, análise e validação; identificar a autoria de cada atuação; preservar versões, submissões, decisões e evidências; registrar pendências sem paralisar automaticamente etapas independentes; permitir a reavaliação das etapas afetadas por correções posteriores; e acompanhar as ações do FORM 4 até sua conclusão ou encerramento formal.

O Bloco 1 do FORM 2 permite ao AAL confirmar a Secretaria, ajustar a unidade informada e avaliar a suficiência da origem histórica. A pergunta 1.3.1 abre por divergência da Secretaria ou quando o levantamento recebe “Não” ou “Parcialmente”. O rascunho aceita preenchimento parcial. Cargo e unidade funcional aguardam fonte autorizada.

Na preparação, “Revisar os 14 blocos” abre o caderno local da REV18. A régua numerada permite selecionar o bloco. Cada item admite comentário, inclusive nos blocos jurídicos sujeitos à D11. O botão de salvamento registra uma revisão da preparação. As condições candidatas aparecem para conferência inclusive quando o ramo ainda não tem respostas.

> **Limite do ensaio demonstrativo.** A preparação do FORM 2 preserva o contrato nuclear e o FORM 1 REV13. O uso institucional depende de autorização específica. FORMs 3 e 4 permanecem planejados.

Para o catálogo inicial, o inventário oferece somente **candidatos**. Alguns campos ajudam a formar e localizar o item; os demais pertencem ao preenchimento e à análise do tratamento:

| Informação do inventário | Destino correto no sistema |
|---|---|
| Nome do serviço, processo ou atividade | Candidato a item do catálogo, sujeito a normalização e deduplicação |
| Secretaria ou unidade principal | Relação entre a Secretaria responsável e o item do catálogo |
| Frequência e unidade executora | Caracterização operacional posterior; não altera a identidade canônica do item |
| Fontes, meios, sistemas e canais — inclusive 156 | Fluxo e transversalidade do tratamento; não são um quarto tipo de objeto |
| Finalidade, hipótese legal, dados e titulares | FORM 1 e análise de legitimidade, nunca o catálogo inicial |
| Retenção, eliminação, segurança, contratos e riscos | Instrumento previsto na Cartilha e análise posterior; não são usados para liberar o G1 |

Nenhuma resposta vira catálogo oficial automaticamente. Os FORMs podem conter grafias diferentes, itens repetidos e dados funcionais ou pessoais que não devem ser copiados para o catálogo. A curadoria utiliza apenas a estrutura necessária, preserva a fonte e a data de referência e publica um identificador canônico depois da conferência.

```mermaid
flowchart LR
    I["Inventários recebidos"] --> E["Extrair somente estrutura<br/>nome · tipo · Secretaria · fonte"]
    I --> X["Sugerir contextos<br/>sem publicá-los automaticamente"]
    E --> C{"Curadoria"}
    X --> C
    C -->|"aprovado"| V["Vínculo vigente<br/>Secretaria ↔ item"]
    C -->|"dúvida ou duplicidade"| R["Revisar com a unidade"]
    V --> T["Catálogo mostrado<br/>na tela de criação"]
    I -. "finalidade · dados · titulares<br/>retenção · riscos" .-> F["FORMs e análise posterior"]
```

#### A tela não deve abrir um catálogo global

O percurso definitivo será em cascata: **Secretaria responsável → serviço, processo ou atividade → itens vinculados à Secretaria → contextos compatíveis com o item**. Assim, um agente de Planejamento não recebe uma lista indiscriminada de objetos de todas as áreas. Se nenhum item ou contexto servir, ele solicitará revisão do catálogo, sem criar uma denominação livre.

No corte atual da PoC, os objetos e seus vínculos continuam fictícios. As relações **Secretaria ↔ objeto** e **objeto ↔ contexto permitido** são persistidas com fonte e vigência. A tela apresenta somente os itens em que uma Secretaria ao alcance do agente aparece como responsável e, depois da escolha do item, somente seus contextos permitidos. O G1 repete as duas conferências no servidor para impedir um envio forjado. A futura curadoria substituirá os vínculos demonstrativos por relações institucionais aprovadas, sem mudar esse percurso.

#### Onde entram os canais, como o 156

Canal não é um quarto tipo ao lado de serviço, processo e atividade. Depois da escolha do objeto, a interface apresenta o catálogo geral fechado de canais ativos. O APA declara os canais habituais aplicáveis ao Registro; vínculos vigentes de `ObjetoCanal` aparecem como sugestões, mas a declaração não cria nem modifica o catálogo mestre.

- Se o canal apenas encaminha a solicitação, ele é apoio do Registro do serviço ou processo.
- Se o próprio canal identifica a pessoa, protocola, grava, mantém histórico ou realiza outro tratamento autônomo de dados pessoais, ele poderá ter Registro próprio.

Essa decisão preserva a transversalidade sem confundir o canal de entrada com o objeto que efetivamente entrega o serviço ou executa o processo.

**Em aberto (O-80):** quem exercerá formalmente a curadoria; quais serão os primeiros itens aprovados; e a lista inicial de contextos de atuação. O método de formação e revisão está definido acima, mas o catálogo definitivo ainda depende dessa decisão institucional. Na PoC, objetos e contextos permanecem fictícios.

### Contexto de atuação e finalidade: duas coisas diferentes

Na LGPD, **finalidade** tem sentido preciso: "realização do tratamento para propósitos legítimos, específicos, explícitos e informados ao titular" (art. 6º, I). Para não confundir, o sistema usa outro nome para a classificação que serve à prevenção de duplicidade: **contexto de atuação**.

| | Contexto de atuação | Finalidade (LGPD) |
|---|---|---|
| O que é | Classificação cadastral do recorte administrativo e funcional em que o tratamento é descrito | O propósito específico do tratamento, informado ao titular |
| Onde fica | Catálogo de contextos de atuação (escolhido, nunca digitado) | FORM 1, com versões e validação |
| Para que serve | Distinguir tratamentos do mesmo objeto e evitar Registros duplicados | Cumprir o art. 6º, I, e orientar o titular |
| Exemplo | CTX-TRIB-03 — Arrecadação e cobrança tributária | Emitir a 2ª via do carnê para que o contribuinte pague o IPTU do exercício |

A finalidade é sempre declarada **dentro** de um contexto de atuação.

**Definição.** Contexto de atuação é a classificação cadastral que identifica o recorte administrativo e funcional no qual o tratamento associado a um objeto é descrito pelo Registro LGPD. É utilizado para distinguir tratamentos autônomos envolvendo o mesmo objeto e para prevenir Registros duplicados. Não substitui a finalidade do tratamento exigida pela LGPD, não representa a hipótese legal e não corresponde necessariamente a uma Secretaria ou unidade organizacional.

Na tela de criação, a diferença é ensinada por um exemplo da Saúde: no fornecimento de medicamento de alto custo, **Assistência farmacêutica** é o contexto de atuação; a finalidade, descrita depois no FORM 1, é utilizar somente os dados de identificação, contato e saúde necessários para verificar os requisitos, fornecer o medicamento e acompanhar a continuidade do tratamento. Em linguagem direta: **finalidade define para que os dados pessoais são utilizados**.

**Pergunta-teste:** *Em qual frente concreta de atuação administrativa este objeto está sendo utilizado ou executado neste Registro?*

A combinação usada na equivalência é: **objeto + contexto de atuação**.

> **A escolha de contextos diferentes permite a análise separada, mas não prova, por si só, que existem tratamentos autônomos.** Quem decide se há um ou dois tratamentos é a análise do tratamento (finalidade, dados, titulares, hipótese legal, riscos — SAD 02, RF-PRC-15), não o código do contexto.

**Não confundir com:**

| Confusão comum | Exemplo do erro | O que é de fato |
|---|---|---|
| Hipótese legal | "Cumprimento de obrigação legal" | A base que autoriza o tratamento (LGPD, art. 7º), registrada no FORM |
| Operação de tratamento | "Coleta e armazenamento" | O que se faz com o dado |
| Nome do serviço | "2ª via do IPTU" | O objeto do catálogo |
| Justificativa genérica | "Cumprir a LGPD" | Não diz em que frente se atua |

#### Exemplos de contextos de atuação (fictícios)

| Código | Contexto de atuação | Descrição |
|---|---|---|
| CTX-TRIB-01 | Gestão cadastral tributária | Manutenção de cadastros utilizados na constituição e administração de tributos municipais |
| CTX-TRIB-02 | Lançamento tributário | Apuração e constituição de créditos tributários municipais |
| CTX-TRIB-03 | Arrecadação e cobrança tributária | Emissão de guias, pagamentos, parcelamentos e cobrança administrativa de tributos |
| CTX-URB-01 | Planejamento territorial | Uso de informações para planejamento urbano, territorial e definição de políticas de ocupação |
| CTX-URB-02 | Licenciamento de obras | Análise, autorização e acompanhamento de obras e edificações |
| CTX-URB-03 | Regularização fundiária | Identificação e regularização jurídica, urbanística e social de imóveis e ocupações |
| CTX-ATD-01 | Gestão do atendimento ao cidadão | Organização de filas, senhas, agendamentos, protocolos e histórico do atendimento |
| CTX-ATD-02 | Gestão de manifestações | Recebimento e tratamento de reclamações, sugestões, elogios, denúncias e solicitações |
| CTX-TRA-01 | Transparência e acesso à informação | Atendimento de pedidos de acesso à informação e acompanhamento de respostas |
| CTX-RH-01 | Administração funcional | Gestão de vínculos, lotações, frequência, férias, remuneração e demais informações funcionais |
| CTX-RH-02 | Saúde ocupacional | Acompanhamento da saúde, segurança e aptidão laboral dos agentes públicos |
| CTX-EDU-01 | Gestão da vida escolar | Matrícula, frequência, avaliação, transferência e histórico de estudantes |
| CTX-SAU-01 | Assistência à saúde | Prestação e acompanhamento de atendimentos e cuidados de saúde |
| CTX-SOC-01 | Proteção e assistência social | Atendimento, acompanhamento e concessão de benefícios socioassistenciais |
| CTX-FIS-01 | Fiscalização administrativa | Planejamento, execução e registro de ações de fiscalização municipal |
| CTX-COM-01 | Contratações públicas | Planejamento, seleção de fornecedores, contratação e gestão contratual |
| CTX-MOB-01 | Mobilidade e trânsito | Gestão da circulação, transporte, fiscalização e segurança viária |
| CTX-AMB-01 | Gestão e fiscalização ambiental | Licenciamento, monitoramento e fiscalização de atividades com impacto ambiental |
| CTX-SEG-01 | Segurança patrimonial | Controle de acesso, vigilância e proteção de instalações e bens municipais |
| CTX-JUR-01 | Representação e defesa jurídica | Gestão de processos judiciais, administrativos e atividades de representação do Município |

O prefixo do código (TRIB, URB, ATD, RH…) forma uma **família**. O mesmo objeto em dois contextos da **mesma família** gera **advertência**, não erro: *"Este objeto está associado a mais de um contexto da mesma família. Confirme se ele é transversal ou escolha um contexto principal."* Pode ser classificação equivocada, duplicação ou objeto legitimamente transversal. A advertência se resolve definindo um contexto principal e os demais como secundários, marcando o objeto como transversal, registrando justificativa curta ou removendo a associação feita por engano. Entre famílias diferentes (ex.: TRIB e URB) não há advertência, pois a transversalidade entre áreas é legítima. Só famílias configuradas como mutuamente exclusivas impedem duas classificações simultâneas.

#### Mesmo objeto em contextos diferentes

**Processo de gestão de servidores**
- Gestão de servidores + Administração funcional
- Gestão de servidores + Saúde ocupacional
- Gestão de servidores + Representação e defesa jurídica

A existência de mais de um Registro dependerá de os tratamentos serem efetivamente autônomos.

**Balcão de atendimento** + Gestão do atendimento ao cidadão: aplica-se quando o balcão tem tratamento próprio (emissão de senhas, agendamento, identificação do cidadão, registro de horário e guichê, sistema próprio). Quando o balcão apenas recebe e encaminha documentos, ele aparece como APOIO no Registro do serviço e não precisa de combinação própria.

#### Exemplos inadequados

- **Contextos amplos demais:** Administração · Prefeitura · Interesse público · Gestão municipal · Atendimento · Cumprimento legal.
- **Nomes de unidades:** Secretaria de Finanças · Departamento de Recursos Humanos · Gabinete · Secretaria de Educação.

### Bases e conjuntos de dados: o terceiro eixo

Uma base de dados como o **Cadastro imobiliário** não é serviço, processo nem atividade: é um **ativo informacional transversal**, usado por várias atividades, cada uma com a sua finalidade. **A base ou conjunto de dados, enquanto ativo informacional, não é assunto de Registro. As atividades que criam, mantêm ou utilizam a base podem constituir tratamentos documentados em Registros.** Por isso fica num catálogo próprio, o **catálogo de bases e conjuntos de dados**. O nome cobre banco de dados, planilha, arquivo físico ou sistema, porque a LGPD protege os dados pessoais onde quer que estejam.

```mermaid
flowchart TB
    subgraph CNL["🚪 Catálogo de canais"]
        CA["Balcão · Portal · Telefone"]
    end
    subgraph OPE["⚙️ Catálogo operacional"]
        direction LR
        S["🟦 Serviço"] -- "é realizado por" --> P["🟩 Processo"] -- "compõe-se de" --> A["🟪 Atividade"]
    end
    subgraph BAS["🗄️ Catálogo de bases e conjuntos de dados"]
        B["Cadastro imobiliário · Cadastro de servidores · …"]
    end
    CNL -. "atende<br/>(muitos para muitos)" .-> OPE
    OPE -. "utiliza<br/>(muitos para muitos)" .-> BAS
    style CNL fill:#4d3d1e,stroke:#d4a017,color:#fff
    style OPE fill:#1e3a5f,stroke:#5b9bd5,color:#fff
    style BAS fill:#3b2a4d,stroke:#9b72cf,color:#fff
```

| Elemento | Exemplo | Papel no modelo |
|---|---|---|
| 🗄️ Base ou conjunto de dados | Cadastro imobiliário | Ativo informacional: não é assunto de Registro e não entra na trava |
| ⚙️ Atividade que cria e mantém a base | Gerir e manter o Cadastro imobiliário | Pode constituir tratamento documentado em Registro: coleta, correção, atualização e conservação dos dados |
| ⚙️ Atividades que utilizam a base | Tributação imobiliária, planejamento urbano, regularização fundiária, fiscalização, atendimento | Podem constituir tratamentos documentados em Registros, cada uma com finalidade própria, ligada à base por "utiliza" |

A atividade de tratamento continua sendo o elemento central para finalidade, hipótese legal, titulares, compartilhamentos e retenção; a base funciona como ativo associado a essas atividades. *🧪 DA-38, item 7 (SAD 10 REV15).*

### Temporalidade, retenção e descarte

Mapear um tratamento não termina em saber **quais dados entram** e **para que são usados**. Também precisamos documentar **por quanto tempo devem permanecer**, **qual fato inicia a contagem** e **o que acontece no final**. Esse cuidado vale para dados pessoais em sistemas, bancos, planilhas, documentos físicos e demais conjuntos de dados utilizados pela atividade.

Na Prefeitura já existe um grupo trabalhando a temporalidade documental. Esse grupo é a referência institucional para os prazos e as destinações. A Jornada LGPD não substitui esse trabalho e não cria uma tabela paralela: ela deve ligar cada tratamento à regra oficial aplicável e apontar claramente quando ainda falta definição.

```mermaid
flowchart LR
    T["Tratamento que utiliza<br/>dados pessoais"] --> R["Identificar a regra oficial<br/>de temporalidade"]
    R --> G{"Regra já foi<br/>aprovada?"}
    G -- "não" --> P["Registrar pendência<br/>sem inventar prazo"]
    G -- "sim" --> C["Documentar marco inicial,<br/>prazo e destinação"]
    C --> E{"Existe impedimento<br/>para o descarte?"}
    E -- "sim" --> S["Suspender a destinação<br/>e registrar o motivo"]
    E -- "não" --> D["Eliminar, anonimizar ou<br/>recolher conforme a regra"]
    D --> V["Guardar evidência da execução,<br/>sem conservar o conteúdo eliminado"]
```

Em termos práticos, o Registro LGPD deverá conseguir informar:

| Pergunta | O que precisa ser documentado |
|---|---|
| Qual regra se aplica? | Código ou referência da tabela de temporalidade e sua versão; enquanto não existir, pendência institucional identificada |
| Quando começa a contagem? | Evento objetivo, como encerramento do processo, término do vínculo ou cumprimento da obrigação |
| Por quanto tempo? | Prazo aprovado, sem estimativa inventada pelo agente |
| Qual é a destinação? | Eliminação segura, anonimização, recolhimento para guarda permanente ou outra destinação formal |
| O descarte está impedido? | Motivo e vigência da suspensão, por exemplo demanda judicial, auditoria, incidente ou obrigação de prestação de contas |
| Como provar a execução? | Quem autorizou, quando ocorreu, qual regra foi aplicada, qual foi o escopo e qual foi o resultado — sem reter novamente os dados descartados |

**Limite atual da PoC:** o FORM 1 sintético ainda não executa descarte nem calcula prazo. Na PoC nuclear, versões e eventos fictícios permanecem preservados para provar integridade e reconstrução da trilha. Isso não significa “guardar dados pessoais para sempre”: a PoC usa somente dados fictícios, e a PoC ampliada deverá incorporar o contrato de temporalidade aprovado antes de automatizar alerta, bloqueio ou destinação. Até lá, não haverá eliminação automática.

### Exemplo: objetos do catálogo e seus Registros

```mermaid
flowchart TB
    subgraph CAT["⚙️ Catálogo operacional"]
        S1["🟦 Serviço<br/>2ª via do IPTU"]
        S2["🟦 Serviço<br/>Certidão de débitos"]
        P1["🟩 Processo<br/>Lançamento e cobrança do IPTU"]
        A1["🟪 Atividade<br/>Cálculo do valor venal"]
        A2["🟪 Atividade<br/>Emissão dos carnês"]
        S1 -. "é realizado por" .-> P1
        P1 -. "compõe-se de" .-> A1
        P1 -. "compõe-se de" .-> A2
    end
    subgraph CNL["🚪 Catálogo de canais"]
        CN["Balcão de atendimento"]
    end
    S1 -. "atendido por" .- CN
    S2 -. "atendido por" .- CN
    RA["📁 Registro A<br/>Atendimento tributário<br/>(2 serviços, mesmo contexto)"]
    RB["📁 Registro B<br/>Lançamento e cobrança do IPTU<br/>(processo e suas atividades)"]
    RC["📁 Registro C<br/>Gestão do balcão<br/>(tratamento próprio do canal)"]
    S1 --> RA
    S2 --> RA
    P1 --> RB
    A1 --> RB
    A2 --> RB
    CN --> RC
    RA -. "utiliza" .-> RC
    RA -. "relacionado a<br/>⚠️ alerta à governança" .-> RB
    style CAT fill:#2b2b2b,stroke:#888,color:#fff
    style CNL fill:#4d3d1e,stroke:#d4a017,color:#fff
    style RA fill:#1e3a5f,stroke:#5b9bd5,color:#fff
    style RB fill:#1e4d2b,stroke:#5cb85c,color:#fff
    style RC fill:#4d3d1e,stroke:#d4a017,color:#fff
    linkStyle 0,1,2 stroke:#aaaaaa
    linkStyle 3,4 stroke:#d4a017,stroke-dasharray:4
    linkStyle 5,6 stroke:#5b9bd5,stroke-width:2px
    linkStyle 7,8,9 stroke:#5cb85c,stroke-width:2px
    linkStyle 10,11,12 stroke:#d4a017,stroke-width:2px
```

*Exemplos ilustrativos.* Linhas cinzas: a hierarquia entre os objetos. Linhas tracejadas laranja: o serviço é atendido pelo canal. Linhas coloridas: a qual Registro cada objeto pertence. Linhas amarelas: relações entre Registros; a relação entre A e B gera um alerta para a governança avaliar se há sobreposição de tratamentos.

Cada regra abaixo traz duas informações separadas: a **situação normativa** (de onde a regra vem e quanto ela já vale) e a **situação na PoC** (o que o código já faz).

| Símbolo | Situação normativa |
|---|---|
| 📘 | **Requisito vigente**: está escrito num SAD em vigor |
| 🔎 | **Interpretação** de um SAD: decorre do texto, mas não está escrita com essas palavras |
| 🧪 | **Decisão provisória da PoC** (SAD 10, DA-36 a DA-39): já vale para a PoC; os SADs afetados serão ajustados na revisão pós-PoC |
| 📝 | **Decisão do Encarregado ainda não registrada no SAD 10**: será levada a uma nova ficha DA (nenhuma no momento) |

#### Organização dos Registros

| Regra | Situação normativa | Na PoC |
|---|---|---|
| O mesmo objeto prestado por várias Secretarias é **um só** Registro, com uma unidade principal e as demais como participantes, **quando se tratar do mesmo objeto, no mesmo contexto de atuação e sem tratamentos materialmente autônomos** | 📘 SAD 02, RF-PRC-06 | Unidade principal ✔; participantes a fazer |
| Vários serviços com as mesmas operações e finalidade podem integrar **um único** Registro (A) | 📘 SAD 02, RF-PRC-13 | ✔ Um Registro com vários objetos |
| Um processo e as suas atividades ficam, em regra, no **mesmo** Registro (B); uma atividade só ganha Registro próprio se tiver tratamento autônomo (ex.: terceirizada, com operador e base próprios) | 🔎 SAD 02, RF-PRC-15 — granularidade a confirmar | ✔ Permitido pelo modelo |
| A hierarquia (serviço realizado por processo; processo composto de atividades) **não** torna os objetos equivalentes: os Registros se ligam por relação | 🔎 SAD 05, 13.1 | Relações no catálogo a fazer |
| Um canal só tem Registro **próprio** quando realiza tratamento autônomo; nele é PRINCIPAL (C) e, nos Registros dos serviços, APOIO. Receber e encaminhar não basta | 📘 SAD 02, RF-PRC-14 + 🧪 DA-36, item 6 | ✔ Catálogo de canais; papéis a fazer |
| Um ou dois Registros? Decide o **tratamento autônomo** (finalidade, dados, titulares, hipótese legal, riscos), não o rótulo serviço, processo ou atividade | 📘 SAD 02, RF-PRC-15 | — (decisão humana) |

#### Prevenção de duplicidade

| Regra | Situação normativa | Na PoC |
|---|---|---|
| **Bloqueio** (determinístico): não pode haver dois Registros em situação bloqueadora nos quais o mesmo objeto, no mesmo contexto de atuação, apareça como PRINCIPAL ou ABRANGIDO — trava no próprio banco de dados | 🧪 DA-36, itens 1 e 7 + DA-38, item 3 (contexto de atuação no lugar de "finalidade") | ✔ Trava por objeto + contexto no próprio banco, inclusive para pedidos simultâneos |
| **Contexto distinto não basta**: permite a análise separada, mas não prova, por si só, que os tratamentos são autônomos | 🧪 DA-38, item 4 | — (decisão humana) |
| **Sem atalhos**: a etapa só vira item próprio do catálogo quando for divisão real e estável do processo; o contexto é escolhido de catálogo, nunca digitado | 🧪 DA-36, itens 4 e 5 + DA-38, item 1 | ✔ Catálogo fictício de contextos (20) |
| **Advertência de família**: mesmo objeto em dois contextos da **mesma família** (ex.: CTX-TRIB-01 e CTX-TRIB-03) exige resolução; famílias diferentes não geram aviso; só famílias configuradas como mutuamente exclusivas impedem | 🧪 DA-38, item 6 + DA-39, item 2 (correção do pedido, justificativa específica ou transversalidade declarada pela governança) | ✔ Implementada e testada (Etapa 2d) |
| **Alerta** (análise humana), em dois momentos: na **criação**, por objetos relacionados no catálogo ou base de dados comum; na **submissão do FORM 1**, por mesma finalidade, titulares, categorias de dados ou compartilhamentos. O sistema não funde nem bloqueia sozinho | 📘 SAD 05, 5.3 + 🧪 DA-36, item 7 + DA-39, item 4 (dois momentos) | ⚙️ Parcial: base comum; relações do catálogo e verificação na submissão a fazer |

### Assunto ou citado: o papel de cada objeto no Registro

Os objetos ligados a um Registro têm um de quatro papéis. Os dois primeiros são o **assunto** do Registro e entram na trava contra duplicidade (🔒); os dois últimos são apenas **citados** e podem aparecer em vários Registros (🔓). À direita, um exemplo:

```mermaid
flowchart LR
    PR["🔒 PRINCIPAL<br/>o objeto que dá nome ao Registro"]
    AB["🔒 ABRANGIDO<br/>objeto cujo tratamento<br/>o Registro descreve"]
    AP["🔓 APOIO<br/>canal, sistema ou<br/>função auxiliar"]
    RE["🔓 RELACIONADO<br/>apenas contexto"]
    subgraph EX["📋 Exemplo: Registro “Lançamento e cobrança do IPTU”"]
        E1["🟩 Processo<br/>Lançamento e cobrança do IPTU"]
        E2["🟪 Atividades<br/>Cálculo do valor venal<br/>e Emissão dos carnês"]
        E3["🟧 Canal<br/>Balcão de atendimento"]
        E4["🟦 Serviço<br/>2ª via do IPTU"]
    end
    PR -. "é o" .-> E1
    AB -. "são as" .-> E2
    AP -. "é o" .-> E3
    RE -. "é o" .-> E4
    style PR fill:#1e3a5f,stroke:#5b9bd5,color:#fff
    style AB fill:#1e3a5f,stroke:#5b9bd5,color:#fff
    style AP fill:#2b2b2b,stroke:#888,color:#fff
    style RE fill:#2b2b2b,stroke:#888,color:#fff
    style EX fill:#1e4d2b,stroke:#5cb85c,color:#fff
    linkStyle 0,1 stroke:#5b9bd5,stroke-width:2px
    linkStyle 2,3 stroke:#aaaaaa,stroke-width:2px
```

*No exemplo, ninguém mais pode abrir um Registro cujo assunto seja o Lançamento e cobrança do IPTU ou as suas atividades, no mesmo contexto de atuação. Já o Balcão e a 2ª via podem ser citados em outros Registros, e o Balcão continua livre para ter o seu próprio Registro, em que será PRINCIPAL.*

### Situação bloqueadora

| Estado do Registro equivalente | Resultado |
|---|---|
| Em andamento | 🔒 Bloqueia |
| Em validação | 🔒 Bloqueia |
| Em execução | 🔒 Bloqueia |
| Suspenso | 🔒 Bloqueia e orienta retomada ou cancelamento |
| Concluído | 🔒 Bloqueia nova criação e orienta reabertura (G10) |
| Cancelado | ✔ Permite novo Registro, com vínculo ao anterior |

*🧪 DA-36, item 2 (SAD 10 REV13). O SAD 04 exige, no G1, a inexistência de Registro equivalente **ativo**. Incluir Suspenso e Concluído vai além dessa expressão literal, mas é coerente com a preservação do mesmo Registro e de seus ciclos. Exige ajuste do SAD 04.*

#### Questão arquitetural: cancelar a partir de Suspenso ou Concluído (G11)

O G11 do SAD 04 só permite cancelar a partir de estado **ativo** (Em andamento, Em validação, Em execução). Isso impedia cancelar um Registro duplicado que já estivesse Suspenso ou Concluído, a não ser por caminhos artificiais (retomar só para cancelar, ou reabrir criando um ciclo novo só para cancelar), que distorceriam a trilha.

| Situação | Onde está |
|---|---|
| 🧪 Decisão provisória: o G11 passa a valer a partir de qualquer estado diferente de Cancelado; motivo escolhido de catálogo; competência reforçada para cancelar Registro Concluído, sem novo ciclo e sem apagar a conclusão histórica | DA-37 (SAD 10 REV14) |
| Consolidação documental | SAD 04 (G11, Figura 2, seção 6.4, pendências e cenários), na revisão pós-PoC (O-82). Não impede a PoC |
| Na PoC | O cenário 8 (duplicidade descoberta depois) depende da implementação dos atos de suspender, concluir e cancelar, já regulados pela DA-37 |

### Como o sistema evita Registros duplicados

**Ordem de verificação (precedência).** Antes de tudo, a triagem define qual é o objeto (um canal sem tratamento próprio não tem Registro; uma parte operacional vira atividade do catálogo). Depois, as verificações seguem sempre esta ordem:

| Ordem | Verificação | Se a resposta for "sim" | Natureza |
|---|---|---|---|
| 1 | **Equivalência bloqueadora**: o objeto já é PRINCIPAL ou ABRANGIDO de outro Registro em situação bloqueadora, no mesmo contexto de atuação? | 🔒 Bloqueia; as etapas seguintes não se aplicam | Determinística (banco de dados) |
| 2 | **Família de contexto**: o objeto já é assunto de Registro em outro contexto da mesma família? | ⚠️ Advertência: exige justificativa | Confirmação humana |
| 3 | **Objetos relacionados** (triagem estrutural): há objetos relacionados no catálogo ou que usam a mesma base de dados? A semelhança material (finalidade, titulares, dados) é verificada depois, na submissão do FORM 1 | 🔔 Alerta à governança | Análise humana posterior |
| 4 | **Resultado** | **Bloquear**, **criar com justificativa** (após 2) ou **criar** (com ou sem alerta) | — |

O fluxograma está dividido em duas partes. As caixas amarelas (📋) mostram como os exemplos da tabela adiante respondem.

#### Parte 1 — Triagem e bloqueio por equivalência (verificação 1)

```mermaid
%% tall
flowchart TD
    N["📁 Novo Registro<br/>para um item do catálogo"] --> C0{"O item é<br/>um canal?"}
    C0 -- "sim" --> CA{"O canal realiza<br/>tratamento autônomo?"}
    CA -- "não" --> APO["🔓 Sem Registro próprio<br/>APOIO nos Registros<br/>dos serviços atendidos"]
    CA -- "sim" --> Q1
    C0 -- "não" --> P{"Trata só de uma<br/>parte operacional?"}
    P -- "sim" --> ET["🧩 A etapa é cadastrada<br/>no catálogo (se for divisão<br/>real e estável) e vira o objeto"]
    ET --> Q1
    P -- "não" --> Q1{"O objeto já é ASSUNTO<br/>de outro Registro em<br/>situação bloqueadora?"}
    Q1 -- "sim" --> Q2{"No mesmo contexto<br/>de atuação?"}
    Q2 -- "sim" --> BL["🔒 BLOQUEADO<br/>o sistema mostra o Registro existente,<br/>o estado e as ações possíveis"]
    Q2 -- "não" --> P2A["➡️ Parte 2<br/>com o contexto já usado"]
    Q1 -- "não" --> P2B["➡️ Parte 2<br/>sem outro contexto"]
    XC["📋 Balcão com senhas e fila → <b>sim</b><br/>balcão que só recebe documentos → <b>não</b>"]
    XP["📋 Entrega dos carnês por empresa<br/>contratada → <b>sim</b>, é parte do<br/>Lançamento e cobrança do IPTU"]
    XQ1["📋 2ª via do IPTU → <b>sim</b>,<br/>já é assunto do Registro A"]
    XQ2["📋 2ª via: TRIB-03 × TRIB-03 → <b>sim</b><br/>Cadastro: URB-01 × TRIB-01 → <b>não</b>"]
    CA -.- XC
    P -.- XP
    Q1 -.- XQ1
    Q2 -.- XQ2
    style BL fill:#5c1e1e,stroke:#d9534f,color:#fff
    style ET fill:#1e3a5f,stroke:#5b9bd5,color:#fff
    style APO fill:#2b2b2b,stroke:#888,color:#fff
    style P2A fill:#1e4d2b,stroke:#5cb85c,color:#fff
    style P2B fill:#1e4d2b,stroke:#5cb85c,color:#fff
    classDef ex fill:#fff8e6,stroke:#d4a017,color:#333
    class XC,XP,XQ1,XQ2 ex
    linkStyle 12,13,14,15 stroke:#d4a017,stroke-dasharray:4
```

#### Parte 2 — Advertências e alertas (verificações 2 e 3)

```mermaid
%% tall
flowchart TD
    A0["➡️ Vindo da Parte 1<br/>sem equivalência<br/>bloqueadora"] --> QF{"O objeto já é<br/>assunto em outro<br/>contexto da mesma<br/>família?"}
    QF -- "sim" --> ADV["⚠️ Advertência<br/>confirmar<br/>transversalidade<br/>ou justificar"]
    QF -- "não" --> Q3
    ADV --> Q3{"Há objetos<br/>relacionados<br/>ou base de dados<br/>em comum?"}
    Q3 -- "sim" --> AL["🔔 ALERTA<br/>à governança<br/>avaliar possível<br/>sobreposição<br/>(não bloqueia)"]
    Q3 -- "não" --> OK["✔ Registro criado<br/>com justificativa<br/>quando exigida"]
    AL --> OK
    XQF["📋 Cadastro<br/>TRIB-01 × TRIB-03:<br/><b>sim</b><br/>URB-01 × TRIB-01:<br/><b>não</b>"]
    XQ3["📋 Entrega dos<br/>carnês: <b>sim</b><br/>Poda de árvore:<br/><b>não</b>"]
    QF -.- XQF
    Q3 -.- XQ3
    style A0 fill:#1e4d2b,stroke:#5cb85c,color:#fff
    style ADV fill:#4d3d1e,stroke:#d4a017,color:#fff
    style AL fill:#4d3d1e,stroke:#d4a017,color:#fff
    style OK fill:#1e4d2b,stroke:#5cb85c,color:#fff
    classDef ex fill:#fff8e6,stroke:#d4a017,color:#333
    class XQF,XQ3 ex
    linkStyle 7,8 stroke:#d4a017,stroke-dasharray:4
```

#### Exemplos (fictícios), cada um percorrendo as duas partes do fluxograma

| Ex. | Pedido | Caminho no fluxograma | Resultado |
|---|---|---|---|
| 1 | Criar um Registro chamado "IPTU" para o serviço **2ª via do IPTU**, contexto *Arrecadação e cobrança tributária* (CTX-TRIB-03) | O objeto já é assunto do Registro A, no mesmo contexto | 🔒 **Bloqueado.** O sistema mostra o Registro A, o estado e as ações possíveis (abrir, solicitar acesso) |
| 2 | Registrar a atividade **Gerir e manter o Cadastro imobiliário** no contexto *Planejamento territorial* (CTX-URB-01), quando ela já tem Registro em *Gestão cadastral tributária* (CTX-TRIB-01) | Já é assunto de outro Registro, mas em contexto distinto e de outra família: sem advertência. O contexto distinto permite a análise separada, mas a autonomia dos tratamentos é confirmada na análise do Registro | ✔ **Criado** |
| 3 | Registrar só a **entrega dos carnês por empresa contratada** | É parte operacional: vira atividade no catálogo e a verificação recomeça. Não é assunto de outro Registro, mas está relacionada ao Lançamento e cobrança do IPTU | 🔔 **Alerta** à governança e ✔ **criado** |
| 4 | Criar um Registro para o serviço **Poda de árvore** | Não é assunto de outro Registro e não tem objetos relacionados | ✔ **Criado** |
| 5 | Registrar a mesma atividade de cadastro em *Arrecadação e cobrança tributária* (CTX-TRIB-03), quando já existe em CTX-TRIB-01 | Contexto distinto, mas da mesma família TRIB: pode ser o mesmo tratamento fatiado | ⚠️ **Advertência**, com justificativa, e ✔ **criado** |

*Proposta em teste na PoC (DA-36 e DA-38), em revisão na Etapa 2d. A PoC já executa os exemplos 1, 2, 4 e 5 e o alerta por base de dados comum; o alerta por relações hierárquicas do catálogo (exemplo 3) depende da curadoria (O-80).*

## O que já funciona

| Item | Situação |
|---|---|
| Conexão Python ↔ PostgreSQL, com senha fora do código | ✔ |
| Livro de atos do domínio e livro de auditoria mensal, com cadeia de hash (DA-26, DA-27) | ✔ três tipos de fraude detectados em simulação |
| Pedido idempotente estrito: chave obrigatória, mesmo resultado na repetição, chave reutilizada com outro conteúdo recusada (DA-26; DA-39, item 5) | ✔ |
| Numeração anual LGPD-AAAA-NNNNN, no fuso de São Paulo (DA-39, item 3) | ✔ |
| Base da PoC `lgpd_poc_v2`, migrações versionadas e base própria de testes | ✔ |
| Pessoas, contas, unidades e designações de papéis | ✔ dados fictícios |
| Segregação de funções, comparando a pessoa e nunca a conta (O-66) | ✔ cenários a, b, c, e, f ¹ |
| Criação do Registro pelo G1, com ciclo 1 e FORM 1 Não iniciado | ✔ ² |
| Catálogo operacional e catálogo de canais, com vínculo vigente `ObjetoCanal` para Serviço, Processo ou Atividade (DA-36, item 6) | ✔ fictícios; sem herança automática e sem atendimentos individuais |
| **Prevenção de duplicidade** (geral) | ✔ Etapa 2d concluída ³ |
| ↳ Catálogos fictícios de contextos (com famílias) e de bases e conjuntos de dados, com a relação "utiliza" | ✔ Implementado |
| ↳ Trava determinística objeto + contexto, no próprio banco | ✔ Implementada |
| ↳ Exatamente um PRINCIPAL por Registro, no próprio banco | ✔ Implementado |
| ↳ Advertência de família, com três resoluções (DA-39, item 2) | ✔ Implementada |
| ↳ Declaração de transversalidade, só pela governança (DA-39, item 2) | ✔ Implementada |
| ↳ Alerta estrutural | ⚙️ Parcial: base comum e vínculos fictícios Secretaria → item → contexto ✔; curadoria institucional continua em O-80 |
| ↳ Semelhança por finalidade, categorias de titulares, categorias de dados e compartilhamentos | ✔ Alerta não bloqueante no I3 (DA-39, item 4) |
| ↳ Testes automatizados (pytest, base própria) | ✔ 189 aprovados, mais o ensaio de volume separado |
| Checkpoint externo da cadeia (SAD 08) | a fazer |
| Rascunho do FORM 1: I1 iniciar preenchimento e I2 salvar, com controle otimista | ✔ |
| ↳ Testes de I1 e I2 | ✔ 14 testes: estado, lacre, cadeia, idempotência, autorização, concorrência, rollback, migração e POC-TS-004 |
| ↳ Tela de I1 e I2 | ✔ Botões ligados ao domínio, opções fechadas, orientação contextual e versão lida enviada no salvamento; 6 testes HTTP específicos |
| Contrato fechado do FORM 1 sintético: categorias selecionadas por código, sem nomes de titulares | ✔ Versão 2; códigos desconhecidos e campos livres são recusados |
| Temporalidade, retenção e descarte | ⚙️ Diretriz registrada; prazos e destinações dependerão da tabela oficial e do grupo municipal responsável; sem eliminação automática nesta etapa |
| Submissão do FORM 1: I3 cria versão imutável e G2 leva o Registro a Em validação | ✔ |
| ↳ Testes de I3 e G2 | ✔ 10 testes: snapshot, cadeias, idempotência, validação, autorização, concorrência, rollback, sobreposição e imutabilidade |
| Retirada antes da análise: I4 devolve o FORM 1 ao rascunho e G3 leva o Registro a Em andamento | ✔ |
| ↳ Testes de I4 e G3 | ✔ 7 testes: estados, cadeias, idempotência, autorização, bloqueio após I13, concorrência, rollback e cenário A11 com Versão 2 |
| Início da análise: I13 atribui a versão a um único agente responsável pela análise, com segregação de funções | ✔ |
| ↳ Testes de I13 | ✔ 8 testes: responsável vigente, estados, idempotência, autorização, segregação pela pessoa, versão atual, concorrência, rollback e migração |
| Reatribuição da análise: I14 troca o responsável vigente sem apagar a autoria anterior | ✔ |
| ↳ Testes de I14 | ✔ 6 testes: autoria preservada, idempotência, competência, segregação, concorrência e rollback |
| Validação: I5 valida a versão e G4 recalcula o estado do Registro | ✔ |
| ↳ Ação obrigatória sintética mínima | ✔ Migração 6; estado, responsável, evidência e vínculos com Registro, ciclo e Instrumento |
| ↳ Testes de I5 e G4 | ✔ 8 testes: caminhos com e sem ação aberta, responsável vigente, idempotência, concorrência, rollback e migração |
| Devolução: I6 preserva a versão, P1 cria a pendência e G3 recalcula o Registro | ✔ |
| ↳ Testes de I6, P1 e G3 | ✔ 9 testes: estados, cadeias, motivo, responsável vigente, segregação, versão, idempotência, concorrência, rollback e migração |
| Assunção e ajuste: P2 atribui a pendência e I7 recria o rascunho da versão devolvida | ✔ |
| ↳ Flags operacionais da tela inicial | ✔ Calculadas: correção solicitada, pendência atribuída, resposta aguardando decisão, complementação solicitada e submissão bloqueada |
| ↳ Testes de P2, I7 e flags | ✔ 9 testes: autorização, flags, idempotência, concorrência, rollback, assunção obrigatória, responsável e retomada do I2 |
| Resposta da correção: P3 registra o lacre do rascunho e congela novas alterações | ✔ |
| ↳ Testes de P3 | ✔ 6 testes: lacre, congelamento, tela desatualizada, responsável, idempotência, concorrência e rollback |
| Decisão da correção: P4 aceita; P5 devolve a mesma pendência; P6 retoma a edição | ✔ P5/P6 restritos à pendência criada pelo I6 |
| ↳ Testes de P4, P5, P6 e novo I3 | ✔ 9 testes: A2a, A2b, lacre aceito, motivo, segregação, idempotência, concorrência, rollback e histórico |
| Conclusão sem medidas: G5 conclui o Registro e o ciclo após a validação | ✔ Competência formal separada e portões objetivos |
| ↳ Testes de G5 | ✔ 8 testes: versão validada, competência, pendências, medidas, Versão 2, idempotência, concorrência e rollback |
| Conclusão com medidas: ação obrigatória finalizada com evidência e G6 conclui Registro e ciclo | ✔ Responsável pela ação separado do agente competente para concluir |
| ↳ Testes da ação e do G6 | ✔ 10 testes: momento e responsável corretos, campos obrigatórios, evidência, encerramento formal, competência, bloqueio, preservação, idempotência, concorrência e rollback |
| Pendência intersecretarial mínima: P1 humano, P2, P3 com evidência e P4 pela origem | ✔ Registro permanece na unidade principal e o FORM 1 não é editado pelo destino |
| ↳ Testes da pendência intersecretarial | ✔ 15 testes: criação, contexto mínimo, designações, fila, flags, resposta, evidência, aceite, propriedade, idempotência, concorrência, rollback de P1/P3/P4 e bloqueio do G5 |
| Demais atos ampliados do workflow | a fazer no M1b |
| Telas (FastAPI + Jinja2) e testes de aceite do M1a (POC-TS-001 a 009) | ⚙️ Em andamento: identidade fictícia, contexto inicial, painel, detalhe, I1/I2, escopo institucional e negação auditada; 15 testes HTTP |

¹ Tentativas negadas ficam registradas na auditoria. O cenário d (substituição) está a fazer.
² O início do preenchimento do FORM 1 será um comando posterior ao G1, como no cenário A1 do SAD 04.
³ Trava determinística por objeto e contexto e exatamente um PRINCIPAL, no próprio banco; um contexto por Registro garantido por chave composta (DA-39, item 1); advertência de família e transversalidade (DA-39, item 2); recusas do banco tratadas pelo nome da regra. A suíte chegou a 189 testes automatizados aprovados em 22/10/2026, inclusive pedidos simultâneos, dezenove testes HTTP, quatro testes específicos de identidade e catálogo institucional, quatro variações da barreira de dados pessoais e uma regressão rápida do gerador de volume. Suspenso e Cancelado continuam testados como regra do banco até a chegada dos atos do M1b.1; Concluído já é alcançado pelos G5 e G6 reais.

### Idempotência, em palavras simples

**Idempotência** é a propriedade de uma operação que produz o mesmo resultado quando executada uma ou várias vezes. Apertar repetidamente o botão do elevador não chama vários elevadores; mandar desligar uma luz já apagada não a desliga outra vez. Em contrapartida, fazer dois depósitos de R$ 100 produz R$ 200 e, portanto, não é uma operação idempotente.

Em Python, `x = 5` é idempotente: repetir a atribuição mantém `x` com o valor 5. Já `x += 5` não é, pois cada execução acrescenta mais 5.

Na PoC, cada pedido recebe internamente um `comando_id`, sem exigir que o agente digite essa chave. Esse mecanismo protege o sistema contra clique duplo, reenvio do navegador, oscilação da rede e pedidos simultâneos. Os testes em `testes/test_idempotencia.py` verificam que:

1. repetir o mesmo pedido devolve o resultado original, sem criar outro Registro;
2. repetir um pedido negado devolve a mesma negação;
3. reutilizar a mesma chave com conteúdo diferente é recusado como reutilização indevida; e
4. dois pedidos simultâneos com a mesma chave produzem um único efeito.

Assim, clicar duas vezes em **Criar Registro LGPD** não deve transformar o mesmo pedido em dois códigos LGPD. Essa proteção é essencial para a confiabilidade da auditoria e da cadeia de eventos.

### O que os 189 testes garantem, em linguagem simples

Os testes atuais exercitam o motor da PoC com dados fictícios e procuram responder a perguntas práticas:

- **Criação do Registro:** uma pessoa autorizada consegue criar o Registro, o ciclo 1 e o FORM 1 juntos; uma conta inativa ou uma pessoa sem o papel necessário não consegue.
- **Prevenção de duplicidade:** o mesmo objeto não ocupa duas vezes o mesmo contexto; objetos apenas citados não bloqueiam; advertências de família e alertas por base comum aparecem sem confundir alerta com proibição.
- **Pedidos repetidos e concorrentes:** um duplo clique ou reenvio não duplica o ato; reutilizar a mesma chave com dados diferentes é recusado; pedidos simultâneos recebem tratamento consistente pelo banco.
- **Numeração e integridade:** os códigos anuais continuam distintos mesmo com criações simultâneas, a virada do ano respeita o fuso de São Paulo e as regras estruturais também são protegidas pelo banco.
- **Autoria e segregação:** a regra olha para a pessoa, não apenas para a conta usada. Assim, trocar de conta não permite que alguém valide ou devolva a própria submissão.
- **Rascunho do FORM 1:** I1 inicia o preenchimento e I2 salva sem deixar uma tela antiga apagar um conteúdo mais novo. Falhas simuladas desfazem a operação inteira, sem deixar metade do trabalho gravada.
- **Preenchimento sem nomes de titulares:** categorias de titulares, dados e destinatários são escolhas de catálogos fechados. Texto livre, campo antigo ou código inventado impede a submissão.
- **Submissão:** I3 e G2 criam uma única versão, atualizam os estados juntos, resistem a envios simultâneos, geram o alerta material e impedem alteração ou exclusão da versão protocolada.
- **Retirada antes da análise:** I4 e G3 devolvem o formulário ao rascunho sem apagar a versão enviada. Uma correção seguida de nova submissão cria a Versão 2 e mantém a Versão 1 no histórico.
- **Início da análise:** I13 entrega a versão mais recente a um único agente responsável pela análise. Quem submeteu não pode analisar o próprio trabalho, nem mesmo usando outra conta; duas tentativas simultâneas não criam duas análises.
- **Troca do responsável:** I14 muda somente o agente responsável atual. Quem iniciou e tudo o que já ocorreu continuam no histórico; uma tela desatualizada não consegue desfazer uma reatribuição mais recente.
- **Validação:** somente o responsável atual da análise pode executar I5. O sistema encerra a análise, torna a versão validada a versão vigente e executa o G4 junto: ação aberta leva a **Em execução**; sem ação aberta, o Registro volta a **Em andamento**.
- **Primeiras telas:** o painel identifica claramente qual agente fictício está sendo simulado, apresenta os mapeamentos que ele pode consultar e destaca suas pendências e próximas ações. Esses avisos são tecnicamente flags calculadas. No detalhe, quem possui autorização de `preenchedor` pode iniciar e salvar o FORM 1; outro papel apenas consulta. Se alguém tentar abrir diretamente um Registro de outra unidade, o sistema nega a consulta e registra a tentativa na auditoria.
- **Identidade e contexto inicial:** cada pessoa fictícia possui matrícula única. Antes do FORM 1, a tela confirma primeiro a Secretaria responsável pelo Registro, dentre aquelas em que o APA esteja autorizado; depois exige um serviço, processo ou atividade coerente com o catálogo, a decisão explícita sobre os canais habituais e um contexto permitido. Ausência de vínculo em `ObjetoCanal` não significa “nenhum”: o APA declara canais ativos do catálogo geral, confirma expressamente que nenhum se aplica ou registra que ainda precisa confirmar. O G1 cria o Registro e o FORM 1 Não iniciado quando os dados essenciais são válidos, preservando a pendência sem convertê-la em ausência.
- **Catálogo por Secretaria e contexto:** a tela não mistura itens de todas as Secretarias nem contextos incompatíveis. Ela apresenta somente os vínculos fictícios vigentes da Secretaria e do item escolhidos; o servidor repete as conferências e recusa um pedido forjado fora da tela.
- **Devolução:** somente o agente responsável atual pela análise pode executar I6. O sistema preserva a versão, cria uma pendência bloqueante para a Secretaria responsável e sua equipe de preenchimento e executa o G3 junto, sem deixar partes soltas se ocorrer uma falha.
- **Assunção e ajuste:** P2 garante que apenas um agente autorizado assuma a pendência; I7 recria o rascunho a partir da versão devolvida e libera novamente o salvamento pelo I2.
- **Resposta e decisão da correção:** P3 lacra a resposta; P4 aceita exatamente esse conteúdo; ou P5 devolve a mesma pendência com motivo e P6 libera outra correção. O novo I3 só cria a Versão 2 quando o rascunho coincide com o lacre aceito.
- **Conclusão sem medidas:** G5 somente conclui quando o FORM 1 está validado, não existe pendência aberta nem ação obrigatória no ciclo e o agente possui competência formal para concluir. Registro e ciclo são encerrados juntos, sem apagar a versão validada.
- **Conclusão com medidas:** a ação só pode ser finalizada pelo seu responsável quando o Registro está Em execução e sempre exige evidência. Um encerramento excepcional também exige motivo. Depois disso, G6 confere todos os portões e um agente com competência formal conclui Registro e ciclo sem apagar a versão nem a comprovação da medida.
- **Participação intersecretarial:** a unidade principal envia uma pendência à fila institucional de outra unidade. Um agente previamente designado assume e responde com entrada, operações, saída, interfaces e evidências; a origem aceita. O destino não edita o FORM 1, o Registro não muda de unidade principal e G5 permanece bloqueado até o aceite.
- **Flags operacionais:** os avisos da tela inicial são calculados a partir da pendência real. Eles mudam de “Correção solicitada” para “Pendência atribuída a você” sem manter uma segunda verdade no banco.

Esses 189 testes são a cobertura automatizada cotidiana do motor e dos primeiros cortes HTTP. Na rodada formal `M1A-20261022-001`, todos foram aprovados, sem falhas, erros ou testes ignorados. O ensaio pesado do POC-TS-009 foi reexecutado com 1.000 Registros, 50.000 eventos, verificação integral de 1.000 cadeias e reconstrução coincidente de 25 projeções. A execução e os pacotes `POC-EV` aplicáveis estão consolidados no relatório formal, e o Encarregado de Dados aceitou o M1a em 22/10/2026.

### Matriz de aceite da PoC nuclear

Em termos simples, o caminho até o aceite é este:

```mermaid
flowchart LR
    R["Regra"] --> C["Cenário POC-TS"]
    C --> A["Teste automatizado"]
    A --> E["Evidência"]
    E --> V["Aceite do M1a"]
```

Hoje, **os nove testes formais estão tecnicamente aprovados e aceitos no M1a**. No `POC-TS-003`, o teste concorrente confirmou a assunção única e a auditoria da tentativa perdedora; no `POC-TS-008`, a carga recusou entradas em formatos pessoais antes do primeiro `INSERT`; no `POC-TS-009`, o ensaio de volume verificou todas as 1.000 cadeias e reconstruiu 25 projeções sem divergência. A rodada identificada e os pacotes `POC-EV` estão prontos para apresentação e transferência à T.I.

| Situação | Testes | O que significa |
|---|---|---|
| ✔ Aprovação técnica | POC-TS-001 a 009 | Rodada identificada concluída e evidências consolidadas. |
| ⏳ Ensaio técnico pendente | Nenhum | O trabalho restante está no fechamento formal, não na criação de outro ensaio técnico. |
| ✔ Aceite do M1a | POC-TS-001 a 009 | Registrado pelo Encarregado de Dados em 22/10/2026, com as limitações conhecidas. |
| ⏳ Transferência técnica | Apresentação à T.I. | A apresentação, os participantes e os encaminhamentos serão registrados posteriormente. |

> 📋 A correspondência teste por teste, os arquivos que já dão cobertura e as evidências que faltam estão na [Matriz de aceite do M1a](docs/aceite/MATRIZ_ACEITE_M1A.md).

> 📊 Os números, tempos e cuidados do ensaio de 1.000 Registros estão no [Relatório técnico do POC-TS-009](docs/aceite/RELATORIO_TECNICO_POC_TS_009.md). Os artefatos operacionais de evidência continuam fora do Git.

> ✅ A rodada formal completa, o resultado dos nove `POC-TS`, os pacotes `POC-EV`, o ambiente e os hashes dos artefatos estão no [Relatório da rodada formal do M1a](docs/aceite/RELATORIO_RODADA_FORMAL_M1A_2026-10-22.md).

### Minuta da Ata de Aceite e Transferência Técnica do M1a

O Encarregado de Dados registrou o aceite do M1a em 22/10/2026, com as limitações conhecidas abaixo. Esta minuta será completada e entregue na apresentação formal à T.I., que caracteriza a passagem técnica e registra participantes, dúvidas e encaminhamentos. O aceite do M1a **não autoriza automaticamente o início da PoC ampliada**, que dependerá de decisão expressa própria.

| Campo | Preenchimento no dia da apresentação |
|---|---|
| Data do aceite do M1a | 22/10/2026 |
| Horário e local da apresentação à T.I. | `[preencher na apresentação]` |
| Unidade que apresenta | Secretaria de Planejamento Urbano e Gestão Estratégica |
| Responsável pelo aceite | Encarregado de Dados |
| Responsável pela apresentação | `[preencher na apresentação]` |
| Representantes da T.I. | `[preencher nomes e funções]` |
| Referência técnica | Commit `df2db0f`, Matriz de Aceite do M1a e Relatório da rodada `M1A-20261022-001` |

**Objeto.** Registrar a apresentação, o aceite e a transferência técnica da PoC nuclear M1a do Sistema Municipal de Governança LGPD, construída exclusivamente com dados fictícios.

**Evidências conferidas.** Foram apresentados o código da PoC, a arquitetura vigente, o percurso do Registro, os nove testes formais `POC-TS-001` a `POC-TS-009`, os resultados reproduzíveis, a cadeia de eventos e os pacotes `POC-EV` aplicáveis. A relação efetivamente entregue deverá ser registrada abaixo:

`[listar arquivos, relatórios, pacotes de evidência e local de guarda]`

**Resultado do aceite.** Assinalar uma opção:

- [ ] M1a aceito sem ressalvas.
- [x] M1a aceito com as limitações conhecidas descritas nesta ata.
- [ ] M1a não aceito; correções obrigatórias descritas nesta ata.

**Ressalvas, limitações e defeitos remanescentes.** Nenhum defeito crítico ou alto pode permanecer aberto para o aceite. Registrar limitações que não impeçam a finalidade do marco e o tratamento combinado:

- checkpoint externo da cadeia e sua custódia institucional permanecem no backlog;
- temporalidade e descarte dependem da tabela oficial e da governança municipal responsável;
- autenticação institucional, integrações, Piloto e produção não pertencem ao M1a;
- apresentação e transferência técnica à T.I. permanecem pendentes.

**Transferência técnica.** O M1a está aceito pelo Encarregado de Dados. A passagem à T.I. será completada quando forem apresentados a visão da solução, as instruções de instalação e execução, o código, os SADs, o README, os testes e as evidências. A direção funcional, o tratamento do backlog e eventual início da PoC ampliada serão objeto de decisão posterior, sem início automático.

**Encaminhamentos e responsáveis.**

| Encaminhamento | Responsável | Prazo ou condição |
|---|---|---|
| Preservar o código, as evidências e a referência do commit aceito | `[preencher]` | `[preencher]` |
| Registrar dúvidas ou limitações identificadas pela T.I. | `[preencher]` | `[preencher]` |
| Deliberar sobre eventual PoC ampliada | Encarregado de Dados | Após leitura do README e decisão expressa |

**Registro dos participantes.**

| Nome | Unidade ou função | Ciência ou assinatura |
|---|---|---|
| `[preencher]` | `[preencher]` | `[preencher]` |
| `[preencher]` | `[preencher]` | `[preencher]` |
| `[preencher]` | `[preencher]` | `[preencher]` |

> A versão preenchida deve receber data, referência do commit e localização das evidências. Se for assinada fora do Git, o README deve registrar apenas a referência e o local de guarda, sem expor assinaturas ou dados pessoais desnecessários.

### Legenda operacional: agentes e funções

A tabela e o diagrama abaixo preservam as funções descritas no desenho anterior da PoC. Na nomenclatura funcional vigente, **APA** designa o agente autorizado a abrir e acompanhar o Registro. O **ARP** responde pelo levantamento factual e o **AAL** pela preparação da análise de legitimidade. A mesma pessoa pode exercer essas funções com as autorizações correspondentes e com identificação do papel em cada ato. A participação do Jurídico, do DPO e da TI segue as competências descritas na [decisão AAL_01](docs/arquitetura/DECISAO_AAL_01_FORM2.md).

Na organização municipal prevista para o levantamento, o **Agente Público Autorizado responsável pelo Registro** é o ponto focal da LGPD designado pela Secretaria. Ele abre o Registro, coordena o levantamento local, acompanha pendências e encaminha o FORM 1. O próprio Agente pode também integrar a equipe e preencher o formulário quando possuir essa autorização. A **equipe responsável pelo preenchimento** reúne ainda outros servidores que executam ou conhecem o serviço, processo ou atividade e descrevem a rotina real sob a coordenação funcional desse Agente. Essa coordenação não altera a subordinação administrativa existente na Secretaria.

| Função exercida | Atuação principal |
|---|---|
| Agente Público Autorizado responsável pelo Registro | Abre o Registro, coordena o levantamento, acompanha pendências e encaminha o FORM 1 |
| Equipe responsável pelo preenchimento | Inicia, salva e ajusta o FORM 1 com as informações fornecidas pelos servidores que conhecem a rotina |
| Analista da T.I. | Examina a versão e solicita correções depois da passagem institucional para a T.I. |
| Validador da T.I. | Decide sobre a validação depois da análise, com segregação de funções |
| Responsável pela ação | Executa a medida e registra sua evidência |
| Agente da fila institucional | Assume e responde pendências destinadas à sua unidade; na PoC, usa o papel técnico provisório `agente_pendencia` |
| Competente para concluir | Executa G5 ou G6; na PoC, a autorização técnica provisória é o papel `concluidor` |
| Instância validadora competente | Inicia ou reatribui a análise |

```mermaid
flowchart TD
    A["Agente Público Autorizado<br/>abre e coordena o Registro"] --> E["Equipe da Secretaria<br/>preenche o FORM 1"]
    A -. "também pode preencher" .-> E
    E --> G{"PoC ampliada concluída<br/>e passagem institucional?"}
    G -- "não" --> P["Planejamento mantém<br/>a condução da PoC"]
    G -- "sim" --> N["Analista da T.I."]
    N --> V["Validador da T.I."]
```

Uma mesma pessoa pode exercer mais de uma função quando possuir autorização e competência, mas a segregação continua valendo. Por exemplo, quem submeteu uma versão não pode iniciar sua análise, validá-la nem devolvê-la. No código, nomes como `responsavel_registro`, `preenchedor`, `analista` e `validador` são identificadores técnicos dos papéis usados para conferir essas autorizações.

Na PoC nuclear, as autorizações técnicas `responsavel_registro` e `preenchedor` são distintas, mas podem ser acumuladas pela mesma pessoa. A massa fictícia demonstra os dois percursos: o Agente principal possui ambas as autorizações e pode abrir e preencher; outro servidor possui somente a autorização de preenchimento e pode colaborar no mesmo Registro. Cada ato preserva autoria individual, controle de versão e auditoria. Os papéis de analista e validador da T.I. são simulados na PoC e somente se tornam atribuições operacionais após a conclusão da PoC ampliada e a passagem institucional do trabalho.

Na preparação do FORM 1 integral, essas funções recebem nomes explícitos: **APA — Agente Público Autorizado**, que abre o Registro, e **ARP — Agente Responsável pelo Preenchimento**, que executa o levantamento factual. APA e ARP podem ser a mesma pessoa. O APA pode indicar outro ARP somente entre pessoas que já possuam conta ativa e designação vigente de `preenchedor` na Secretaria; a indicação não cria permissão. O sistema mantém separadamente o APA de abertura, o APA em exercício, o ARP atual e o executor de cada ato e, futuramente, o agente que submeter a versão.

O primeiro incremento dessa preparação foi verificado por uma suíte completa de **206 testes** no banco exclusivo `lgpd_poc_teste`. Depois do Bloco 1, a **Etapa visual 1** passou a abranger também a porta de entrada, a execução do fluxo, os ramos próprios de Ouvidoria e e-SIC e participantes registrados em ocorrências independentes. A Etapa visual 2 abrange os **Blocos 4 e 5**: categorias de titulares e representantes e as 35 categorias de dados do item 5.1, sem cadastrar pessoas. Em 5.1, `A confirmar` é exclusivo; `Outro` admite complemento descritivo de até 200 caracteres, que pode faltar no rascunho e será obrigatório na futura submissão. Não há conversão, migração, cópia ou sincronização automática com o FORM 1 nuclear nem entre os itens 4.2.5.1 e 5.1. Tipo e nome do objeto continuam reaproveitados da abertura; respostas parciais são aceitas; catálogo, autoria, idempotência, controle de versão, atomicidade e cadeia de eventos são protegidos. A rodada de estabilização preservou participantes ao resalvar o Bloco 1, separou respostas condicionais ativas do histórico inativo e tornou funcional a navegação entre as Etapas 1 e 2; as Etapas 3 e 4 continuam visíveis e desabilitadas. Após a implementação isolada do Bloco 5, a regressão completa aprovou **246 de 246 testes**. Os Blocos 6 a 14 e a submissão integral continuam pendentes; o FORM 1 sintético do contrato 2 permanece inalterado.

#### APA e SAA — autorização de governança e acesso aos dados

**APA — Agente Público Autorizado:** agente formalmente autorizado a abrir Registros LGPD e exercer as prerrogativas previstas no fluxo de governança do sistema.

**SAA — Servidor com Acesso Autorizado:** servidor público que, no exercício de suas atribuições, possui autorização institucional para acessar ou realizar operações de tratamento de dados pessoais necessárias às atividades sob sua responsabilidade, respeitando finalidade, necessidade, controles de acesso e orientações institucionais.

Todo APA que acessa dados pessoais deverá possuir a autorização correspondente, mas nem todo SAA é APA. A condição de SAA não confere automaticamente competência para abrir, validar ou administrar Registros LGPD, nem substitui a designação e a autorização exigidas do ARP. **SAA não constitui, por si só, um novo perfil de acesso ao sistema.** Esta definição documental não modifica perfis, permissões ou o funcionamento dos formulários.

Na pergunta **9.1 do FORM 1 Integral**, a expressão de apresentação “Servidor com acesso autorizado” deve ser entendida como SAA: descreve acesso aos dados do tratamento inventariado, sem atribuir competências de APA. Os identificadores e valores canônicos persistidos permanecem preservados. A harmonização terminológica da Cartilha, da apresentação e dos demais documentos fica registrada para um marco posterior de revisão; esses materiais não foram alterados nesta entrega.

#### Continuidade institucional do APA

O Registro LGPD permanece sob responsabilidade da Secretaria mesmo quando muda a pessoa que exerce a função de APA. Cada Secretaria pode possuir **um titular ativo** e **um ou mais suplentes formalmente designados**; a designação registra situação, vigência, fundamento administrativo e quem registrou a autorização. A massa da PoC usa somente identidades e fundamentos fictícios.

Na **substituição temporária**, uma autoridade institucional autorizada informa o suplente, o titular substituído, o motivo e o período. O suplente somente atua durante esse intervalo; seus eventos registram o executor real e, em `em_nome_de`, o titular representado. O encerramento registra o retorno do titular. Na **sucessão definitiva**, um suplente vigente passa a titular, o mandato anterior é encerrado e o evento preserva quem autorizou, o titular anterior, o sucessor, o motivo e a data. O banco impede mais de um titular ativo e mais de uma substituição temporária aberta por Secretaria; comandos repetidos são idempotentes e disputas simultâneas resultam em uma única substituição.

Essas mudanças não transferem nem reabrem Registros. `Registro.criado_por` continua identificando imutavelmente o APA que realizou a abertura; formulários, respostas, eventos, evidências e o ARP permanecem inalterados. Se o ARP também precisar mudar, deverá ser usado seu procedimento próprio e auditável. A tela do Registro apenas identifica o **APA de abertura**, o **APA em exercício** e o **ARP atual**; ainda não existe uma interface administrativa para cadastrar designações, iniciar/encerrar afastamentos ou registrar sucessões. Nesta PoC, o papel técnico provisório `governanca_protecao_dados` registra essas autorizações, e ninguém pode conceder a si próprio poderes de APA. Uma substituição que alcance o fim previsto deixa de conferir exercício ao suplente, mas deverá ser encerrada formalmente antes de se abrir outra.

Após este incremento, a regressão completa aprovou **257 de 257 testes** no banco exclusivo `lgpd_poc_teste`, incluindo titular em exercício, suplente dentro e fora da vigência, retorno, sucessão definitiva, preservação do Registro, ARP e rascunho, recusas, trilha de eventos, idempotência, concorrência, rollback e migração. O contrato nuclear 2 e os Blocos 1 a 5 do FORM 1 integral permanecem preservados.

A associação catalogal de canais foi generalizada de `ServicoCanal` para `ObjetoCanal`, preservando os vínculos anteriores, suas vigências e a unicidade de cada par vigente. A migração 14 renomeia a estrutura e sua chave, sem copiar ou apagar linhas; no banco de demonstração, os três vínculos fictícios anteriores foram preservados, com as duas chaves estrangeiras e o índice único parcial íntegros. A regressão completa aprovou **267 de 267 testes**, incluindo a continuidade institucional do APA e dez cenários específicos de canais. Essa preparação estrutural ainda não seleciona canais na abertura nem os transporta para o formulário. O desenho funcional de **múltiplos canais** continua registrado no [Plano de estabilização antes do Bloco 5](docs/planejamento/PLANO_PRE_BLOCO_5_FORM1.md), e o campo `2.1` permanece de escolha única até incremento posterior.

Na abertura ampliada, depois de escolher Secretaria, tipo e objeto, o APA visualiza o catálogo geral ativo e confirma os canais aplicáveis — podendo declarar um ou vários, declarar expressamente que nenhum se aplica ou registrar que ainda precisa confirmar. Vínculos vigentes de `ObjetoCanal` aparecem como sugestões, mas não limitam a declaração nem são modificados por ela. A confirmação produz um retrato histórico ligado ao Registro: guarda situação, versão do contrato G1, códigos e nomes exibidos, origem de cada canal, autoria e data; mudanças posteriores no catálogo não reescrevem esse retrato. A migração 18 preserva as projeções anteriores, identifica seus itens como `VINCULO_OBJETO` e habilita `DECLARACAO_APA` sem regravar eventos antigos. O G1 nuclear permanece compatível no esquema 2; novas aberturas ampliadas usam o esquema 4.

**Abertura e designação do ARP — Incremento 8X.** O formulário G1 marca e valida Secretaria, natureza, item oficial, decisão sobre canais e contexto; recusa valores forjados também no servidor e preserva as escolhas quando encontra erro. A ajuda de contexto acompanha a seleção e diferencia contexto de finalidade. Depois da criação, o Registro permanece com pendência explícita de atribuição até o APA escolher entre assumir o preenchimento — desde que também seja `preenchedor` — ou indicar outro agente elegível, identificado por matrícula fictícia e nome. A infraestrutura já existente registra autor, ARP, data, Registro, versão e evento, sem conceder acesso por simples indicação. APA de abertura, APA em exercício, sucessões, ARP e históricos anteriores permanecem separados e preservados; a submissão integral continua bloqueada.

**Correções da avaliação visual — Incremento 8Y.** A abertura agora identifica explicitamente como demonstrativos e não homologados os vínculos entre Secretaria, tipo, objeto e contexto. A interface continua exibindo somente relações cadastradas e orienta o APA a solicitar revisão quando não houver item ou contexto aplicável, sem permitir texto livre nem escolha por aproximação. Não houve redistribuição de objetos entre Secretarias: a carga é fictícia e não existe fonte institucional autorizada que sustente uma competência real diferente. Nos canais, a tela separa confirmação de canais identificados, confirmação expressa de que nenhum canal se aplica e informação ainda insuficiente. Naquele incremento, objetos sem vínculo em `ObjetoCanal` ainda impediam a criação; essa limitação histórica foi superada exclusivamente pelo 8AA, descrito abaixo. A designação diferencia **ARP atual**, **ARP selecionado para designação** e **Confirmar designação do ARP**, deixando explícito que selecionar não confirma nem concede acesso. Termos de desenvolvimento e contratos foram retirados da jornada operacional; o questionário resumido legado permanece tecnicamente preservado, recolhido entre os recursos da demonstração.

**Coerência da abertura e consulta de duplicidades — Incremento 8Z.** A cascata Secretaria → tipo → objeto → contexto passou a ser reconciliada também no servidor: uma mudança que invalide objeto ou contexto limpa explicitamente a seleção dependente, enquanto o domínio continua recusando valores forjados. A trava de equivalência permanece inalterada. Quando ela encontra duplicidade, a abertura apresenta código, objeto, Secretaria, contexto, situação e acesso direto somente para Registros que a identidade já pode consultar; conflitos fora do alcance permanecem sem identificadores ou conteúdo exposto. No painel inicial, os mapeamentos passaram de tabela comprimida para cartões responsivos, preservando a proporção 60/40 em telas largas, os contadores, as ações e a lógica de providências. A regressão automatizada foi aprovada, e o painel em tela larga foi conferido pelo responsável funcional sem cortes aparentes; a inspeção visual integral não foi concluída porque a automação não confirmou a URL com segurança. As três conferências manuais aceitas como ressalvas, sem aprovação funcional, estão no [`BACKLOG_VERIFICACOES_VISUAIS_8Z.md`](docs/planejamento/BACKLOG_VERIFICACOES_VISUAIS_8Z.md). O impacto da evolução posterior dos canais ficou registrado em [`PROPOSTA_CANAIS_DECLARADOS_APA_8Z.md`](docs/planejamento/PROPOSTA_CANAIS_DECLARADOS_APA_8Z.md).

**Canais habituais informados pelo APA — Incremento 8AA.** O campo 4 da abertura passou a oferecer três estados exclusivos: canais conhecidos, nenhum canal aplicável e informação ainda a confirmar. Quando conhece os canais, o APA seleciona um ou vários itens do catálogo geral ativo; vínculos vigentes do objeto são apenas sugestões. A declaração direta vale somente para o Registro, não altera `ObjetoCanal` e preserva autoria, data, versão do contrato G1 e origem de cada item. Canal inexistente, inativo, repetido ou combinado com estado contraditório é recusado. A situação “a confirmar” fica explicitamente pendente e não é tratada como ausência. A migração 18 é não destrutiva para o histórico existente e sua reversão é bloqueada quando houver conteúdo exclusivo do esquema 4. Os contratos 2 e 3 permanecem inalterados, assim como a pergunta `2.1`, que continua distinguindo a porta de entrada inicial do retrato dos canais habituais. A interface foi conferida com objeto fictício sem vínculos em largura estreita e larga, sem corte horizontal. O ensaio automatizado declara Presencial, Telefone e WhatsApp corporativo sem criar vínculos no catálogo do objeto.

O catálogo geral reconhece oito modalidades institucionais: **Presencial / balcão de atendimento, Telefone, Central 156, Portal da Prefeitura, WhatsApp corporativo, E-mail institucional, Ouvidoria e e-SIC**. Seus nomes são apresentados sem o sufixo “fictício”; isso reconhece a existência municipal da modalidade, mas não homologa o catálogo completo nem afirma que determinado objeto utilize o canal. A migração 19 acrescenta somente as três modalidades ausentes e atualiza os nomes das cinco já existentes. Ela não cria `ObjetoCanal`, não altera Registros anteriores e não reescreve os nomes preservados em seus snapshots. A escolha factual de WhatsApp não aprova juridicamente seu uso, dispositivo, repositório ou política de backup. A consolidação final do 8AA foi verificada por **493 de 493 testes aprovados**.

**Coerência do preenchimento — Incremento 8AB.** A interface mantém um único aviso geral de demonstração e apresenta identidades simuladas sem repetir o sufixo “fictício”, sem alterar os dados persistidos. “Envio à T.I.” não integra a jornada: os 14 blocos permanecem no sistema, e o bloqueio atual é descrito como indisponibilidade da **conclusão institucional**. A tela projeta somente a designação vigente do ARP, reconhece quando o APA também exerce essa função e distingue canais declarados, inexistência expressamente declarada, informação pendente e Registro histórico sem declaração verificável. A REV13 não foi alterada: ajuda contextual diferencia circulação interna, órgão público externo e entidade privada. O salvamento informa alterações pendentes e operação em curso e confirma o horário somente após resposta do servidor; o duplo acionamento é bloqueado na interface e a repetição do mesmo comando continua protegida pela idempotência do domínio. A conclusão institucional e os FORMS 2 a 4 continuam fora deste incremento. A regressão integral aprovou **498 de 498 testes**.

**Conferência interna preparatória — Incremento 8AC.** O ARP autorizado pode solicitar a conferência interna do APA sobre uma versão exata do rascunho, inclusive quando ainda há campos obrigatórios ativos incompletos. O comando preserva um snapshot técnico imutável, autoria, data, versão, lacre, auditoria e cadeia de eventos; repetição, concorrência e falha transacional não criam solicitações duplicadas. O APA em exercício recebe no painel a providência **“FORM 1 aguardando conferência interna”** e consulta somente a versão apresentada. Quando APA e ARP são a mesma pessoa, solicitação e consulta continuam atos distintos. A projeção `aguardando_conferencia_interna_apa` é deliberadamente separada do fluxo futuro de conclusão: não submete, não homologa, não publica, não envia à T.I. e não altera os estados do Registro ou do FORM 1 sintético. A migração 20 criou essa projeção auditável e sua reversão protege solicitações pendentes. Naquele incremento, devolução, confirmação institucional definitiva e liberação da submissão permaneciam fora do escopo. A regressão integral aprovou **507 de 507 testes**.

**Devolução e reapresentação interna — Incremento 8AF.** Diante de uma solicitação pendente, o APA em exercício pode consultar exatamente a versão apresentada e devolvê-la ao ARP com justificativa obrigatória. O ARP recebe no cartão do Registro a providência **“Corrigir FORM 1”**, consulta a justificativa, retoma o mesmo rascunho e somente pode reapresentá-lo depois de salvar ao menos uma alteração. Cada apresentação gera um snapshot imutável próprio: a reapresentação S2 não sobrescreve S1, e o histórico distingue solicitação, devolução, autoria, papel exercido, data, justificativa e versão. A migração 21 acrescenta esse histórico sem reescrever snapshots anteriores e recusa reversão quando ela apagaria devoluções ou reapresentações. Autorização, idempotência, concorrência e rollback permanecem transacionais; quando APA e ARP são a mesma pessoa, os dois atos continuam explícitos e separados por papel. O ciclo é exclusivamente preparatório: não confirma a conclusão, não homologa nem habilita a submissão institucional. A regressão integral aprovou **527 de 527 testes**. A inspeção visual automatizada do fluxo não foi verificada porque o controle do computador não conseguiu confirmar com segurança a URL local; essa proteção não foi contornada, e a ressalva não equivale a aprovação visual.

**Confirmação da conferência interna — Incremento 8AG.** Diante de uma apresentação pendente, o APA em exercício pode confirmar explicitamente o mesmo snapshot que consultou. O ato registra pessoa, matrícula funcional fictícia preservada no evento, papel APA, momento, apresentação, versão do rascunho e evento auditável; remove somente a projeção da solicitação pendente e mantém o snapshot e todo o histórico consultáveis pelos perfis já autorizados. Tela desatualizada, agente não autorizado, repetição e concorrência não produzem duas decisões. Quando APA e ARP são a mesma pessoa, apresentação e confirmação continuam comandos separados, praticados em papéis distintos. A migração 22 acrescenta exclusivamente os metadados da confirmação e recusa reversão que apagaria uma decisão. A confirmação é preparatória: não submete, não homologa, não valida juridicamente e não declara conformidade à LGPD. A regressão integral aprovou **536 de 536 testes**. A inspeção visual automatizada continua **não verificada**; isso não equivale a aprovação visual.

**Separação da jornada operacional e do questionário sintético — Incremento 8AH.** A jornada normal do Registro passou a conduzir exclusivamente ao **FORM 1 Integral REV13**: sem ARP confirmado, a designação é apresentada antes da edição; depois da confirmação, as ações identificam explicitamente **Iniciar**, **Continuar**, **Corrigir** ou **Consultar FORM 1 Integral**. A ação **Iniciar FORM 1 Integral** do painel executa diretamente o comando de abertura do rascunho e posiciona o ARP no Bloco 1, sem exigir um segundo botão. As ações de cada bloco distinguem o salvamento do rascunho integral do avanço de navegação. As informações administrativas foram reunidas na área secundária **Informações do Registro — somente leitura**. O questionário do contrato 2 não foi removido nem reinterpretado: permanece íntegro e independente em rota técnica controlada, rotulada **Questionário sintético legado — recurso exclusivo de demonstração técnica**, mas não é oferecido por link na página operacional do Registro nem integra seus redirecionamentos. Não houve migração, alteração dos contratos, dos 128 campos ou da matriz. A regressão integral aprovou **541 de 541 testes**. A inspeção visual automatizada permanece **não verificada** porque a segurança do navegador não confirmou a URL local; a proteção não foi contornada, e a conferência manual continua necessária.

**Navegação e experiência de preenchimento — Incremento 8AD.** Os antigos mostradores semicirculares foram substituídos por indicadores textuais compactos que separam blocos com respostas salvas, blocos visitados apenas nesta sessão e campos com pendências segundo a política atualmente configurada. Esses números não declaram bloco concluído, conformidade, conferência ou submissão. Na designação do ARP, a interface apresenta somente os controles correspondentes à escolha temporária do APA: assumir pessoalmente o preenchimento ou selecionar outro agente elegível. A designação vigente permanece identificada e só muda após confirmação pelo comando auditável já existente. Nos Blocos 1 a 13, as ações distinguem **Anterior**, **Salvar rascunho** e **Salvar e avançar**; o Bloco 14 substitui o avanço pelo acesso à pré-validação. Avanço sem alterações não cria salvamento redundante, duplo acionamento é bloqueado e, se o servidor recusar o salvamento, os valores digitados são preservados no navegador para nova tentativa. O encaminhamento interno e os snapshots do 8AC permanecem independentes e íntegros. Não houve migração, alteração dos contratos ou liberação da submissão institucional. A regressão integral aprovou **510 de 510 testes**. A inspeção visual automatizada não foi concluída porque o mecanismo de segurança não confirmou a URL local do navegador; essa proteção não foi contornada, portanto a conferência visual em telas larga e estreita permanece como ressalva manual.

**Serviço, Processo e Atividade são classificações independentes.** Podem possuir relacionamentos opcionais entre si e nenhum vínculo é herdado automaticamente. Associar vários canais ao mesmo objeto também não cria vários Registros LGPD: os canais descrevem meios habituais de entrada, não atendimentos individuais. Este incremento não altera o FORM 1, a pergunta `2.1` nem as condicionais de Ouvidoria e e-SIC.

No Incremento 3, a pergunta canônica `2.1` conservou seu identificador, texto e posição no Bloco 2, mas passou a exibir ao ARP, sem nova digitação, os canais historicamente confirmados pelo APA. Esse retrato é somente para consulta e usa os códigos e nomes preservados no Registro, sem depender de mudanças posteriores no catálogo. A interface e o domínio impedem que o ARP sobrescreva a confirmação do APA. O retrato distingue: um ou vários canais declarados; nenhum canal por decisão expressa; confirmação pendente; e Registro anterior sem confirmação histórica. A REV13 pergunta pela porta pela qual a demanda chega **inicialmente**, enquanto o retrato do APA contém canais **habituais** e pode ser múltiplo; por isso não ocorre conversão artificial para uma escolha única. As ramificações de Ouvidoria e e-SIC continuam dependendo somente de canais efetivamente identificados; a confirmação pendente não é interpretada como resposta negativa. Não houve nova migração naquele incremento. A regressão integral aprovou **292 de 292 testes**.

No Incremento 4, os identificadores canônicos `OUV.1` a `OUV.4` e `ESIC.1` a `ESIC.2` foram preservados e passaram a ser condicionados pelo retrato histórico dos canais, sem inferência pelo nome apresentado. Ouvidoria e e-SIC ativam seus ramos de forma independente; quando ambos foram confirmados, os dois ramos aparecem uma única vez, e canais genéricos — inclusive portal, telefone ou 156 — não são equiparados a eles. Registros antigos sem confirmação histórica conservam a resposta legada de `2.1` e seus dados, sem transformar ausência de confirmação em resposta negativa. A migração 16 acrescenta ao catálogo uma classificação opcional limitada a `Ouvidoria` e `e-SIC` e a copia para o snapshot das novas confirmações; não há preenchimento retroativo nem reinterpretação do histórico. A regressão integral aprovou **300 de 300 testes**.

No Incremento 5, os **Blocos 6 a 10** foram incorporados ao rascunho integral com os identificadores, controles, alternativas e condicionais da REV13: origem dos dados; operações de tratamento; sistemas, meios, canais e suportes; perfis de acesso; e envio, disponibilização ou saída. As respostas parciais continuam permitidas, ramos que perdem aplicabilidade deixam a resposta ativa sem apagar seu histórico, e opções inexistentes, repetidas ou forjadas são recusadas. Os itens `6.2.2`, `9.2.2` e `10.4` reutilizam o catálogo canônico de categorias do item `5.1`, sem criar cópias independentes. No Bloco 8, a condição documental relativa a WhatsApp foi implementada para a alternativa canônica existente `WhatsApp corporativo`; a referência da matriz a WhatsApp pessoal permanece como lacuna de decisão, sem criação de alternativa nova. Os Blocos 11 a 14 e a submissão integral permanecem pendentes. Nenhuma migração de banco foi necessária neste incremento, pois os novos campos usam o rascunho JSON versionado já existente.

No Incremento 6, os **Blocos 11 a 14** completaram os 128 identificadores do rascunho REV13: armazenamento e dependência de terceiro; guarda e destinação; exposição física ou visual; e achados e pendências. As condicionais seguem a matriz canônica, o prazo do item `12.1.1` aceita somente número, e as alternativas `Nenhuma das situações acima`, `A confirmar` e `Não se aplica` do item `13.1` são aceitas apenas isoladamente. Nenhuma exclusividade pendente dos demais campos foi criada por analogia. Não houve migração, pois o envelope JSON versionado já comporta esses blocos. A conclusão dos 14 blocos **não habilita a submissão integral**, que depende de incremento próprio, das validações de obrigatoriedade ativas e das decisões humanas ainda registradas neste documento.

**INSTRUÇÃO_FORMS01_01 — Etapa A (05/11/2026):** a ajuda “Entenda esta pergunta” de `13.1` diferencia ausência de exposição identificada, não aplicabilidade e informação ainda a confirmar. Reutiliza o componente existente, sem criar referência editorial à Cartilha e sem alterar alternativas, exclusividade, matriz ou respostas. Verificação focal e regressão pertinente: **51 testes aprovados**; aceitação visual **NÃO VERIFICADA**.

**Revisão focalizada dos Blocos 12 e 13 (06/11/2026, instrução também denominada FORMS01_06):** corrigida a ajuda de `13.1`: cada título e explicação formam um grupo vertical, isolado do estilo global de listas em três colunas. Textos, alternativas e exclusividade permanecem iguais. Inspeção focal no navegador com dados fictícios em base de teste confirmou a disposição vertical em tela larga/estreita e abertura/fechamento por teclado; não equivale a aceite humano integral. **94 testes aprovados**, com um aviso preexistente Starlette/AnyIO. Decisão funcional confirmada em 06/11/2026: manter a extensão GUARDA-v1 e sua adoção explícita pelo ARP, sem implementar a proposta de seleção múltipla em `12.3`. A REV13 original continua preservada; a extensão separa as quatro operações sem conversão automática de respostas. Não houve mudança de enunciados, opções, contratos, matriz ou persistência do Bloco 12. O cenário sem destinação definida foi reproduzido por teste de salvamento, reabertura e pré-validação, sem exigência artificial de evidência/destino. Diagnóstico e decisão registrada no [backlog](docs/planejamento/BACKLOG_AJUSTES_POC_AMPLIADA.md#revisão-focalizada-dos-blocos-12-e-13--06112026).

**INSTRUÇÃO_FORMS01_03 — Extensão optativa do Bloco 13 (05/11/2026):** a versão `F1-C3-REV13-EXT-MEDIDAS-v1`, com matriz própria `MATRIZ-F1-REV13-EXT-MEDIDAS-v1`, separa guarda física (`13.2`) e bloqueio de estações (`13.2.1`), ambas facultativas e independentes. A REV13 original conserva seus 128 IDs; a extensão tem 129 IDs efetivos. O ARP autorizado adota explicitamente a extensão, preservando snapshot, enunciado e resposta agregada anteriores; as novas respostas começam vazias. Rascunhos, snapshots, consultas e eventos identificam a versão. Não há conversão automática, migração ou liberação de submissão. O catálogo/matriz declarativo e a compatibilidade estão na [especificação da extensão](docs/arquitetura/EXTENSAO_FORM1_REV13_MEDIDAS_V1.md). Verificação: **32 testes focalizados** e **624/624 na regressão integral**, sem falhas, somente em `lgpd_poc_teste`. Aceitação visual **NÃO VERIFICADA**.

**INSTRUÇÃO_FORMS01_04 — Revisão versionada do Bloco 12 (05/11/2026):** a extensão optativa `F1-C3-REV13-EXT-GUARDA-v1` individualiza procedimentos, evidências e localização por operação, além de modalidades múltiplas e destino da transferência. A adoção explícita pelo ARP preserva snapshot, enunciados e respostas agregadas; novas respostas começam vazias. Procedimentos e evidências são facultativos; localização é condicional à evidência correspondente, e modalidades/destino à existência de transferência. Rascunhos incompletos continuam permitidos. As extensões dos Blocos 12 e 13 são independentes: base REV13 = 128 IDs, somente MEDIDAS = 129, somente GUARDA = 139, ambas = 140 (`F1-C3-REV13-EXT-MEDIDAS-GUARDA-v1`). Não há conversão automática, migração ou avaliação de adequação jurídica. Catálogo/matriz, numeração e compatibilidade: [especificação da extensão GUARDA](docs/arquitetura/EXTENSAO_FORM1_REV13_GUARDA_V1.md). Submissão institucional bloqueada; aceitação visual **NÃO VERIFICADA**. Verificação: **652/652 testes aprovados**, incluindo 28 novos testes da extensão; um aviso preexistente de descontinuação Starlette/AnyIO.

No Incremento 8E, a pré-validação consultiva passou a oferecer **navegação assistida** para cada pendência de campo ativo: o ARP pode abrir diretamente a etapa correspondente e posicionar o foco na pergunta ou seção relacionada, com destaque visual discreto e anúncio textual do destino. Campos condicionais não são forçados a aparecer; quando o destino exato não está disponível, a interface conduz ao bloco e explica a dependência. Metadados institucionais sem fonte autenticada, como `0.2` e `0.3`, e regras globais de governança permanecem deliberadamente sem links inoperantes. A navegação não altera respostas, versões ou estados e não habilita a submissão integral.

No Incremento 8F, a interface passou a projetar visualmente a classificação da matriz versionada: `*` indica campo obrigatório, `**` campo obrigatório em alguns casos e `****` campo facultativo. Quando uma condição documentada se torna ativa, `**` é substituído por `*` e pelo texto “Obrigatório neste caso”; condições inativas continuam ocultas e contabilizadas como não aplicáveis. O marcador `*** Recomendado` permanece apenas na legenda como categoria reservada, pois nenhum campo possui essa classificação na matriz vigente. As siglas `DP` e `DPS` acompanham exclusivamente as categorias do catálogo classificadas, respectivamente, como dado pessoal comum e dado pessoal sensível, sem relação com a obrigatoriedade da pergunta. A sinalização usa texto, símbolo e cor, com contraste AA, foco visível e redução global de movimento conforme a preferência do usuário. Nenhuma regra da matriz foi alterada e a submissão integral permanece bloqueada.

No Incremento 8G, os comandos de salvamento do FORM 1 passaram a retornar à pergunta ou ao bloco de origem, preservando a etapa visual e apresentando confirmação acessível e perceptível de sucesso ou falha. A indicação do ARP exibe a matrícula fictícia e o nome do responsável atual e diferencia alteração, confirmação repetida e comando já processado; repetições não criam nova atribuição, evento ou versão. Essas correções não modificam permissões nem concedem acesso por simples indicação, não introduzem salvamento automático e mantêm a submissão integral bloqueada.

No Incremento 8H, a área **Próxima providência** passou a orientar o servidor logo após a identificação dos responsáveis, usando exclusivamente a atribuição e as permissões vigentes. O ARP autorizado inicia o FORM 1 na primeira pergunta ou continua pela primeira pendência ativa da pré-validação; quando não existe campo obrigatório incompleto, a ação conduz à revisão consultiva. O APA que indicou outro ARP visualiza a identidade fictícia do responsável sem receber ação indevida, e estados sem ação explicam o impedimento. Os cartões estão identificados como **Etapas do FORM 1** e continuam livremente navegáveis quando há rascunho, sem introduzir fluxo dos FORMS 2 a 4 nem liberar a submissão integral.

No Incremento 8I, o cabeçalho operacional passou a apresentar **FORM 1 — Levantamento Inicial do Tratamento de Dados Pessoais**, mantendo os identificadores técnicos somente no código e na documentação. O objetivo descreve a coleta, utilização, compartilhamento, armazenamento e proteção dos dados; o bloqueio da submissão aparece separadamente como situação operacional. O detalhe do Registro exibe o nome catalogado do contexto acompanhado do código, e APA de abertura, APA em exercício e ARP usam a mesma convenção de matrícula fictícia e nome. Nenhuma regra, permissão, contrato ou condição de salvamento foi alterada.

No Incremento 8J, cada um dos 14 blocos passou a indicar sua posição nas quatro etapas e a oferecer duas ações independentes de navegação após o mesmo salvamento: permanecer no bloco ou seguir ao próximo, inclusive na mudança de etapa. O Bloco 14 conduz à pré-validação consultiva, sem criar submissão. Rascunhos incompletos continuam permitidos, e a interface preserva a etapa, posiciona o foco no destino e mantém a navegação livre. A legenda diferencia DP e DPS da obrigatoriedade; os itens `2.8`, `2.9` e `2.10` explicam, respectivamente, atendimentos, estoque de registros e ocorrências; e um separador externo explicita onde termina o FORM 1 integral e começa o instrumento sintético da PoC nuclear. Nenhuma regra de domínio, pergunta, permissão ou contrato foi alterada.

No Incremento 8K, um painel compacto passou a reunir a jornada e as pendências do FORM 1 em dois mostradores semicirculares independentes. O mostrador azul da jornada usa somente a escala dos 14 blocos; o mostrador de pendências usa contador e texto, sem percentual, ponteiro ou denominador artificial, ficando âmbar quando há respostas obrigatórias faltantes e verde somente quando não há campo obrigatório ativo incompleto. Um evento imutável identifica que houve salvamento; a interface distingue separadamente se o bloco possui respostas efetivamente registradas. Bloco sem pendência significa apenas ausência de campo obrigatório ativo incompleto na pré-validação vigente, sem representar conclusão ou conformidade. A visita a um bloco não cria evento nem altera o rascunho: é mantida somente na sessão do navegador e apresentada explicitamente como tal. O painel mostra posição atual, blocos visitados na sessão, blocos com respostas salvas, eventos de salvamento, distribuição das respostas obrigatórias faltantes, próxima pergunta pendente e dependências institucionais em grupo separado. Os indicadores não apresentam percentual de conformidade nem estimativa de tempo, e a submissão integral continua bloqueada.

No Incremento 8L, a ação principal ao final dos Blocos 1 a 13 passou a ser **Salvar e avançar para o próximo bloco**, enquanto **Salvar e permanecer neste bloco** ficou como ação secundária. O Bloco 14 oferece acesso à pré-validação consultiva depois do salvamento, sem submeter o formulário. O comportamento seguro introduzido no 8J foi preservado: rascunhos incompletos podem ser salvos, uma falha mantém o ARP no bloco de origem com alerta acessível e o avanço atravessa etapas sem retornar ao cabeçalho. O mostrador **Jornada percorrida** recebeu um ponteiro azul-escuro que representa exclusivamente a posição atual entre os 14 blocos; ele não mede conclusão. O mostrador **Pendências a resolver** continua sem ponteiro e sem escala artificial, usando somente o contador real da pré-validação.

No Incremento 8M, cada ação de avanço passou a identificar explicitamente o número e o título catalogado do próximo bloco. Após o salvamento, a interface prioriza somente o bloco de destino, inclusive na mudança de etapa, posiciona o foco em seu título e mantém os demais blocos acessíveis pelo mapa da jornada e pelos cartões das quatro etapas. Essa apresentação recolhida é apenas visual: respostas, formulários, eventos e versões permanecem intactos. O avanço continua sendo de exatamente um bloco; o Bloco 14 conduz somente à pré-validação consultiva, e a ação secundária continua salvando sem sair do bloco atual.

No Incremento 8N, o painel inicial passou a separar **próximas providências de preenchimento** das **pendências e ações institucionais**. Quando a pessoa conectada é o ARP atual, possui designação vigente de preenchedor e existe rascunho integral ativo, o painel identifica o Registro e o objeto, informa a situação do FORM 1 e a quantidade de campos obrigatórios ativos incompletos calculada pela mesma pré-validação consultiva usada no detalhe. A ação **Continuar FORM 1** leva à primeira pendência navegável ou, quando não há resposta obrigatória faltante, à revisão da pré-validação. APA ou outro perfil sem autorização de edição não recebe essa ação. Nenhuma pendência formal, permissão, estado ou regra de submissão foi criada ou alterada.

No Incremento 8O, a tela inicial passou a apresentar, lado a lado em computadores, **Mapeamentos disponíveis para você** e **O que precisa da sua atenção**. O primeiro painel mantém todos os Registros que a pessoa pode consultar e oferece a ação secundária **Ver detalhes do Registro**; o segundo contém somente providências efetivamente permitidas e identifica o Registro correspondente. O contador de atenção representa Registros distintos com providências, mesmo quando um deles possui mais de um alerta. Em telas pequenas, as providências são apresentadas antes dos mapeamentos. A reorganização não altera permissões, estados, regras de pré-validação ou fluxos institucionais.

**Correção focalizada posterior ao 8AD.** A apresentação em duas listas foi substituída por um único cartão por Registro LGPD. Cada cartão distingue a situação do Registro da situação do FORM 1 e agrega as providências que as projeções existentes atribuem ao agente conectado, com responsável e ação autorizada. Quando não há ação para aquele perfil, o cartão informa isso discretamente e, quando conhecido, identifica o APA ou ARP responsável pela próxima etapa. Os contadores gerais de Registros consultáveis e Registros com providências permanecem independentes; nenhuma autorização, estado, contrato ou regra de submissão foi alterada.

No Incremento 8P, o mapa dos 14 blocos foi consolidado como uma régua horizontal compacta e reutilizável, com navegação direta, foco no título de destino e estados textuais para bloco visitado, respostas salvas, pendências ativas e bloco ainda não preenchido. Alterações digitadas e ainda não salvas permanecem na página durante a navegação, mas geram aviso antes da troca de bloco e ao tentar sair da página. O ponteiro continua representando exclusivamente a posição atual; visita, evento de salvamento, respostas registradas e ausência consultiva de pendências são fatos distintos e nenhum deles declara conclusão ou conformidade. A separação do instrumento sintético deixou de anunciar prematuramente o fim do FORM 1 Integral. A apresentação do item `6.1.1` passou a perguntar pela origem dos dados pessoais e a orientar contra o registro de nomes, CPF ou identificadores de cidadãos, preservando identificador, armazenamento, matriz e catálogo REV13.

**Registrado para o próximo incremento visual, sem implementação no 8M:** calibrar o ponteiro da jornada nos Blocos 1, 7 e 14; avaliar indicadores compactos que permaneçam visíveis durante o percurso; separar progresso acumulado entre sessões da posição atual; e somente avaliar ponteiro de pendências se houver escala quantitativa institucionalmente fundamentada.

**Pendências de UX para revisão posterior:** pesquisa de ARP por matrícula e nome, com tratamento de homônimos; seleção da unidade receptora por catálogo institucional, depois da identificação das fontes e dos códigos oficiais; ajuda e nomenclatura inequívocas para distinguir compartilhamento com unidades municipais, órgãos externos e terceiros; identificação explícita da **Secretaria responsável** no painel inicial; alinhamento visual dos indicadores **Registros** e **Providências** na revisão visual consolidada; orientação operacional de APA e ARP na futura Cartilha; e revisão da apresentação do botão “Salvar rascunho (I2)” no instrumento sintético, sem interferir em seu contrato. A diferença entre as quatro etapas internas do FORM 1 e os quatro FORMS do sistema recebeu reforço visual no Incremento 8J; os demais itens estão apenas registrados e não foram implementados.

As alternativas `DST-ORGAO-MUNICIPAL`, `DST-ORGAO-PUBLICO-EXTERNO` e `DST-OPERADOR-CONTRATADO` pertencem exclusivamente ao **FORM 1 sintético legado do contrato 2**, preservado e recolhido em “Outros recursos do ambiente de demonstração”. Elas não são alternativas do FORM 1 Integral REV13, cuja identificação estruturada de destinatários utiliza os itens `10.2` e `10.2.1`. Qualquer mudança semântica nesses códigos legados exige versionamento próprio; seus rótulos e snapshots históricos não são reinterpretados pela interface operacional do Integral.

A edição servida pela aplicação permanece a REV30.13. A REV30.14 consolidada e a revisão editorial candidata REV30.15 não substituem automaticamente os destinos das ajudas.

**Ajuda contextual da Cartilha — piloto 8W e integração REV30.13 (04/11/2026).** O piloto 8W oferecia oito orientações com referência textual à REV30.11, sem acesso ao documento. A integração atual reutiliza **Entenda esta pergunta**, atualiza as oito referências para a Cartilha **REV30.13, de 03/11/2026**, e acrescenta **Consultar este item da Cartilha (abre em outra aba)**. A consulta abre diretamente a seção, sem navegar, salvar ou recarregar o FORM 1. A orientação de `2.1` distingue os canais confirmados pelo APA, ausência expressamente confirmada e Registro antigo sem confirmação histórica; não delega ao ARP a alteração da confirmação.

O mapa editorial único em `app/ajudas_cartilha_form1.py` associa **ID REV13 → seção com identificador estável → edição → destino local**. Cobre **22 perguntas**: as oito originais (`2.1`, `2.11`, `2.12`, `4.1`, `5.1`, `6.1`, `7.1`, `9.1`) e a expansão seletiva (`2.13`, `2.13.1`, `3.2`, `3.3`, `3.4`, `3.4.1`, `3.5`, `8.7`, `8.8`, `8.8.1`, `8.9`, `10.8`, `10.8.1`, `12.1`). As ajudas seguem as condicionais e os componentes existentes, inclusive participantes repetíveis. A leitura não modifica a matriz, os 128 campos, os contratos, as permissões ou as respostas. O FORM 1 continua factual; a consulta não decide legitimidade jurídica.

**Disponibilização restrita à PoC local.** Colocar uma cópia do documento original `CARTILHA_LGPD_HORTOLANDIA_REV30_13_MARCO_03-11-2026.docx` em `documentos_locais/cartilha/`, na raiz do checkout. Essa pasta está excluída do Git e não é montada em `/estaticos`. O original editorial permanece inalterado. O leitor `app/cartilha_local.py` verifica o SHA-256 da edição conferida, extrai as seções diretamente do DOCX e apresenta textos, quadros, subseções e imagens incorporadas em HTML de leitura adaptado à tela. Não depende de PDF, números de página, bibliotecas externas, macros ou recursos remotos. A diagramação do Word não é reproduzida integralmente.

A rota somente de leitura `/registros/{registro_id}/cartilha/REV30.13/{secao_id}?conta_id=...` exige conexão de loopback e autorização existente para consultar o Registro. A PoC deve ser executada em `127.0.0.1`, sem publicação ou proxy externo. Usa a identidade simulada já existente: **não constitui autenticação institucional**. As respostas não permitem cache e não oferecem download público. O documento e seu HTML gerado **não são enviados ao GitHub**. Se o arquivo estiver ausente, inacessível, alterado ou sem a seção esperada, a ajuda e a referência permanecem, mas o link não é exibido; acesso direto a destino indisponível retorna mensagem de indisponibilidade. Uma nova edição exige conferência editorial, novo hash e atualização explícita do mapa; não substituir automaticamente o arquivo mantendo referências antigas.

**Verificação da integração.** Oito testes focalizados aprovados e regressão integral com **566/566 testes aprovados**, sem migrações. Os testes focalizados usam um DOCX sintético e verificam destinos das 22 perguntas, limites das seções, subseções e quadros, permissões, restrição local, arquivo ausente/divergente, condicionais e preservação do rascunho. A inspeção real em 04/11/2026 conferiu a seção 5.2 em tela larga e estreita (largura efetiva informada pelo navegador: 520 px), foco por teclado e abertura em outra aba com preservação de resposta ainda não salva; o valor de teste foi restaurado sem gravação. Essa amostra não representa aceite visual integral das 12 seções nem aprovação institucional. Para aceite funcional, repetir a consulta em uma pergunta de consentimento, participante, WhatsApp, divulgação e retenção, retornar à aba original e conferir a permanência das respostas. A submissão institucional permanece bloqueada.

**Correção consolidada de usabilidade — 03/11/2026.** A navegação entre blocos usa posicionamento compartilhado com foco no título, margem para a mensagem operacional fixa e reposicionamento após o carregamento, respeitando uma navegação posterior do usuário. A área do bloco possui altura mínima para permitir o alinhamento também de blocos curtos. Falhas de acesso ao armazenamento da sessão deixam de interromper a navegação e o envio; nesse caso, a recuperação auxiliar local fica indisponível, mas o rascunho salvo no servidor permanece preservado. Anterior e Salvar rascunho são ações secundárias; Salvar e avançar é a principal, com destino informado fora do botão. A projeção de interface omite somente instruções que reproduzem integralmente as alternativas documentais com círculos ou caixas: foram identificados 86 campos no catálogo com esse padrão, incluindo 2.1, 2.12, 2.13 e campos de participantes. O catálogo canônico e as orientações substantivas são preservados. Testes HTTP e ensaio JavaScript com DOM simulado verificam navegação, foco, sessão anterior e armazenamento bloqueado; não constituem aprovação visual. **ACEITAÇÃO VISUAL NÃO VERIFICADA**: o usuário deverá conferir o mesmo Registro fictício em tela larga, estreita e por teclado, continuando o FORM 1, salvando o Bloco 2, avançando ao 3 e retornando ao 2; verificar título e primeira pergunta visíveis, hierarquia dos botões, ausência de alternativas duplicadas e recuperação das respostas após recarregar. Progresso, pendências, pré-validação e conferência interna continuam acessíveis; a submissão institucional permanece bloqueada. Não houve migração nem mudança de contratos ou matriz.

Verificação técnica da correção consolidada de 03/11/2026: **544/544 testes aprovados**, incluindo o ensaio JavaScript de navegação em DOM simulado. Esse resultado não substitui a aceitação visual manual indicada acima.

**Conclusão dos defeitos remanescentes de navegação e layout — 03/11/2026.** A avaliação manual posterior ao commit `23524d5` não aceitou o posicionamento e os rodapés. A âncora no título deixava a identificação da etapa acima do alvo; a área de preenchimento permanecia depois das extensas seções de acompanhamento, e o rodapé flexível continuava dependente do contêiner de cada bloco. A correção mantém as âncoras canônicas, mas calcula a rolagem a partir do início da seção inteira, com foco no título e compensação da mensagem fixa. O painel da etapa ativa é reposicionado no DOM antes do progresso e das pendências, sem clonar formulários ou descartar respostas; acompanhamento, conferência e pré-validação permanecem abaixo e acessíveis. A altura mínima artificial introduzida na correção anterior foi removida. Um rodapé compartilhado agrupa status do salvamento, grade das ações e indicação do próximo bloco em linhas independentes; a grade adapta-se à largura disponível. O ensaio JavaScript com DOM e geometria simulados verifica blocos longos/curtos, limites de rolagem, retorno e armazenamento bloqueado; o teste HTTP confere a mesma estrutura dos rodapés dos Blocos 2 e 3 e preservação do salvamento. **ACEITAÇÃO VISUAL NÃO VERIFICADA**: a confirmação final depende do usuário no navegador real. Teste único: atualizar a página com Ctrl+F5, entrar como ARP fictício, continuar o Bloco 2, salvar e permanecer, avançar ao 3, voltar pelo Anterior e recarregar; conferir identificação completa da etapa, título e primeira pergunta visíveis, três ações alinhadas em janela larga, destino abaixo dos botões e respostas recuperadas; repetir em janela estreita e por teclado. Não houve alteração de campos, catálogo, matriz, contratos, regras condicionais, permissões, auditoria, versões ou bloqueio da submissão institucional.

Verificação técnica da conclusão dos defeitos remanescentes: **545/545 testes aprovados**, com 23 testes focalizados aprovados antes da regressão. A aprovação automatizada não constitui aceitação funcional ou visual pelo usuário.

**Pacote consolidado P1 de usabilidade — 03/11/2026.** Campos de texto equivalentes do FORM 1 Integral compartilham largura responsiva e tipografia institucional, sem alterar tipos ou limites. Rótulos e instruções estão associados programaticamente aos controles; grupos de alternativas têm nome acessível e destinatários repetíveis possuem identificadores HTML distintos. Os rodapés distinguem conteúdo persistido sem alterações, alterações locais e salvamento confirmado após retorno positivo. A orientação permanente esclarece que salvar rascunho não conclui nem submete o FORM 1; falhas preservam a recuperação das respostas já existente.

Junto à justificativa de devolução, o ARP autorizado pode localizar uma pergunta pelo número ou título e escolher seu destino, reutilizando a navegação existente. O localizador não interpreta o texto do APA nem altera justificativa, snapshots ou condições de visibilidade. O comando geral “Corrigir FORM 1 Integral” continua retomando a primeira pendência disponível; não identifica automaticamente o campo mencionado. Respostas facultativas “A confirmar” são relacionadas separadamente como avisos informativos navegáveis, sem aumentar o contador de obrigatórios incompletos ou impedir salvamento/conferência. Após confirmação, o resumo distingue a versão conferida, o encerramento daquela conferência e a responsabilidade do ARP pelo rascunho, sem atribuir nova tarefa.

O ciclo de apresentação, devolução, correção, reapresentação e confirmação foi verificado manualmente pelo responsável funcional em 03/11/2026 no Registro fictício `LGPD-2026-00004`; esse aceite permanece restrito ao cenário exercitado. A regressão integral de encerramento aprovou **561/561 testes**, incluindo seis novos testes do pacote e ensaios JavaScript de busca, foco condicional e feedback. **ACEITAÇÃO VISUAL NÃO VERIFICADA para este pacote P1.** Conferência manual: (1) em janela larga e estreita, revisar 2.3, 2.12.1 e 2.12.2 e percorrer controles/ocorrências pelo teclado e leitor de tela; (2) editar, desfazer, salvar, avançar e voltar ao painel, verificando mensagens e retomada; (3) na devolução, buscar 2.4 ou parte de um título e testar destino condicional inativo; (4) marcar “A confirmar” em facultativo, salvar e conferir o aviso separado dos obrigatórios; (5) consultar uma apresentação confirmada e seu histórico. Os indicadores objetivos do 8AD permanecem; não houve migração nem mudança de contratos, matriz, permissões ou estados. A submissão institucional permanece bloqueada.

**Retorno seguro ao painel durante o preenchimento — 03/11/2026.** O link anteriormente disponível apenas no início da página passa a integrar uma barra compacta que permanece acessível durante a rolagem dos 14 blocos, para a mesma conta da página. A posição dos títulos e da mensagem de salvamento considera a altura real dessa barra. A detecção compara os controles com os valores carregados (incluindo seleções, campos condicionais e formulários de ocorrências); abrir um bloco ou desfazer uma edição não gera aviso de alteração. Sem edições, o retorno é direto. Com edições, um diálogo oferece **Salvar e voltar**, **Sair sem salvar** e **Continuar preenchendo**. Escape cancela a saída enquanto não há envio em andamento; fechar/recarregar a aba utiliza a proteção nativa do navegador, sujeita às limitações desse recurso.

Salvar e voltar reutiliza as rotas, comandos, autorizações e validações existentes, sem outro mecanismo de persistência. Se houver edições em vários blocos, envia os formulários alterados sequencialmente, respeitando condições e atualizando somente as chaves técnicas confirmadas pelo servidor. O retorno ocorre após as confirmações; em recusa, falha de conexão ou versão concorrente, mantém a página e as respostas locais. Cada comando continua sendo uma transação independente: em falha posterior, os blocos anteriormente confirmados permanecem salvos, e isso é informado ao servidor. Repetição de uma tentativa sem resposta mantém a mesma chave e conteúdo; uma edição posterior exige resolver a tentativa anterior antes de reutilizá-la. Sair sem salvar não desfaz gravações já confirmadas. Não há migração, alteração de contratos, matriz, permissões ou conferência interna; a submissão institucional permanece bloqueada.

**ACEITAÇÃO VISUAL NÃO VERIFICADA.** Os ensaios técnicos de JavaScript usam DOM simulado, não comprovam a apresentação no navegador real. Aceitação manual: atualizar com Ctrl+F5; como ARP fictício, percorrer os Blocos 2, 3 e 7 em janela larga e estreita; verificar que a barra permanece acessível sem cobrir etapa, título ou perguntas; testar retorno direto sem editar; editar e testar separadamente cancelar, descartar e salvar/retornar, reabrindo para conferir o último valor persistido. Repetir por teclado (Tab, Enter e Escape), testar uma falha de conexão e confirmar permanência na página com a edição preservada. Como APA sem preenchimento autorizado, confirmar retorno para a própria conta sem novos controles de edição. Conferir também Anterior e Salvar e avançar. A aprovação automatizada não substitui o aceite funcional do usuário.

Verificação técnica do retorno seguro: **548/548 testes aprovados** na regressão completa, além dos 13 testes focalizados executados durante a implementação. Os testes de JavaScript executam o código de saída e navegação com DOM simulado, incluindo descarte, cancelamento, falhas, repetição, versão concorrente, múltiplos blocos e compensação da altura da barra. Não houve alteração no banco demonstrativo.

**Manutenção da região de leitura ao salvar e recarregar — 03/11/2026.** O posicionamento inicial focava novamente o título do bloco após o POST/GET e durante a recarga, sem memorizar a região de leitura. Salvar rascunho agora registra uma intenção visual de permanecer próxima à última pergunta editada, consumida uma única vez no retorno. A recarga recupera o bloco e a região de leitura pela entrada do histórico do navegador. A memória contém somente identificadores de controles e geometria, isolada por Registro e conta; não grava respostas nem substitui o rascunho do servidor. A restauração ocorre depois da preparação da página, sem disputar o posicionamento com a rolagem automática do navegador. Se o controle deixou de existir ou está oculto por uma condição, utiliza uma posição limitada ao bloco, sem abrir a ramificação. Sem memória disponível, conserva a navegação ao início do bloco. Anterior, Salvar e avançar e destinos explícitos continuam levando ao bloco escolhido; a saída segura não foi modificada.

**ACEITAÇÃO VISUAL NÃO VERIFICADA.** Critério manual: no meio de um bloco longo, editar uma pergunta e salvar o rascunho; conferir a resposta recuperada e a proximidade da pergunta, sem voltar à área administrativa. Rolar para outra região e usar Ctrl+R; conferir o bloco e a região restaurados. Repetir em bloco curto e tela estreita, verificar mensagens sem sobreposição e testar Anterior, Salvar e avançar e Voltar ao painel. Recarga não equivale a salvar edições pendentes; a proteção de saída existente permanece. Não houve alteração de contratos, respostas, regras condicionais, permissões, banco ou submissão institucional.

Verificação técnica da manutenção da região de leitura: **550/550 testes aprovados** na regressão completa; **15 testes focalizados aprovados**. Os ensaios de JavaScript executam a retomada e a navegação com DOM e geometria simulados, incluindo isolamento por conta/Registro, memória indisponível, controle condicional oculto e ausência de reposicionamento antigo ao avançar. A verificação automatizada não constitui aceite visual.

**Clareza do fluxo de conferência interna — 03/11/2026.** O cartão de cada Registro apresenta a situação da conferência e a versão apresentada, com percurso expansível e acesso ao histórico. Na seção **“Conferência interna pelo APA” do FORM 1**, o mesmo componente aparece diretamente, em modo compacto, sem abertura de seção recolhida e separado do histórico. Também é reutilizado na consulta do APA: ARP preenche → apresenta uma versão preservada → APA confere → devolve justificadamente para correção/reapresentação ou confirma a conferência daquela versão. Setas e conexões distinguem o percurso e suas duas alternativas, adaptando-se à disposição vertical em telas estreitas. O destaque corresponde somente ao estado persistido; as outras etapas representam caminhos possíveis, não atos já concluídos. São identificados APA em exercício, ARP vigente e responsável pela próxima providência, sem criar tarefas nem ampliar permissões. O ajuste de localização não altera posicionamento automático, rolagem, âncoras, navegação ou comandos.

A decisão do APA apresenta duas áreas distintas: **Opção A — Confirmar conferência interna** e **Opção B — Devolver para ajustes**. A confirmação exige ciência explícita na interface e, com JavaScript disponível, um diálogo que identifica Registro, versão e consequências. O foco inicial fica em cancelar; somente a confirmação final envia o comando existente. Sem suporte ao diálogo, permanece a ciência obrigatória e o botão identificado pela versão. Essa proteção de interação não substitui a autorização, a idempotência ou o controle de concorrência do servidor. A devolução mantém justificativa obrigatória e o mesmo comando auditável.

Após confirmar, fica explícito que não há decisão de conferência pendente para aquela apresentação. O histórico conserva versão e autoria; um rascunho posterior não é considerado conferido automaticamente. A continuidade do preenchimento depende exclusivamente do estado e das permissões já existentes. Conferência, devolução e confirmação são atos internos: não significam aprovação jurídica, homologação, submissão institucional ou conformidade à LGPD. Continua permitido apresentar uma versão com campos obrigatórios incompletos. Não houve alteração de banco, contratos, matriz ou regras de governança; a submissão institucional permanece bloqueada.

Verificação técnica desta correção: **33 testes focalizados** e **554/554 testes na regressão completa**, executados no banco isolado de testes. A cobertura inclui os dois papéis exercidos pela mesma pessoa, versão apresentada versus rascunho posterior, estados exibidos, consulta autorizada, cancelamento, Escape, confirmação explícita e prevenção de envio repetido na interação. Houve somente o aviso de descontinuação já existente na dependência Starlette/AnyIO, sem falhas.

**ACEITAÇÃO VISUAL NÃO VERIFICADA.** Procedimento de aceite manual, com Registros fictícios: (1) como ARP, apresentar uma versão e verificar no cartão o encaminhamento ao APA; (2) como APA, abrir a versão exata e distinguir as opções A/B, testar cancelar e Escape no diálogo sem produzir decisão; (3) devolver com justificativa e conferir a providência do ARP, corrigir e reapresentar; (4) confirmar explicitamente a nova versão, verificar a retirada da providência e o histórico das duas apresentações; (5) repetir com APA=ARP, em tela estreita e somente por teclado, verificando foco, legibilidade e ausência de cortes. A conferência já confirmada não deve ser usada para experimentar devolução: utilize outra apresentação fictícia pendente. Testes automatizados de HTML, projeção e interação JavaScript não substituem esse aceite.

**Consulta e preenchimento — correção P1 de 04/11/2026.** As informações institucionais, progresso, legendas, pré-validação, situação da conferência e histórico compartilham fundo cinza-claro hachurado e identificação **Somente leitura**. O estilo não desabilita links, expansão de detalhes ou navegação. Os campos do ARP autorizado permanecem editáveis, sem esse hachurado.

Para perfis autorizados apenas à consulta, os 14 blocos apresentam perguntas e respostas salvas, inclusive participantes e destinatários repetíveis, sem criar controles de edição. A interface identifica o ARP vigente e distingue pergunta ainda não respondida de condicional não aplicável; eventuais respostas anteriores preservadas são identificadas como tais. Os comandos passam a indicar **Consultar pergunta**, com destino real na pergunta. Para o ARP, **Ir à pergunta** mantém o controle editável e alinha o início da pergunta abaixo da barra fixa, inclusive em grupos extensos como `5.1`. Um destino ausente ou uma condição inativa produz orientação explícita, sem retorno silencioso ao início. A navegação preserva os mecanismos existentes de aviso de alterações não salvas, retomada e saída segura.

**Verificação visual parcial, sem aceite integral.** No navegador real foram conferidos o destino de consulta de `5.1` e `2.4` para APA, a identificação do responsável, ausência de controles editáveis, foco por teclado e leitura em janela larga e estreita (largura efetiva de 693 px, sem transbordamento horizontal). Para ARP, foi conferido o foco no controle habilitado de `5.1`, com o título em região visível. O ensaio visual de troca de bloco com alteração ainda não salva foi interrompido por indisponibilidade da automação do navegador; não foi considerado aprovado nem houve gravação desse ensaio. **ACEITAÇÃO VISUAL INTEGRAL NÃO VERIFICADA.**

Verificação técnica: cinco novos testes focalizados aprovados. A regressão percorreu os **571 testes**, com 568 aprovações e três comparações antigas de texto/classes de apresentação incompatíveis com a sinalização nova. Essas verificações foram atualizadas mantendo os critérios de ordem dos componentes e separação do legado; os **19 testes dos quatro arquivos envolvidos passaram na reexecução**, sem alteração posterior no código da aplicação. Resultado consolidado: 571 testes verificados sem falhas remanescentes. A cobertura inclui destinos de consulta/edição, foco, condicionais, ocorrências repetíveis, ausência de escrita na consulta e negativas de permissão. Permanece o aviso de descontinuação preexistente de Starlette/AnyIO.

Roteiro mínimo de aceite manual: (1) como APA com outro ARP, consultar `5.1` e `2.4` pelas pendências e verificar respostas, responsável e ausência de edição; (2) como ARP, ir às mesmas perguntas, editar sem salvar, alternar blocos, cancelar a saída e conferir a preservação das respostas; depois salvar e recarregar para confirmar retomada; (3) repetir em tela estreita e por teclado, expandir histórico/ajudas e abrir a Cartilha, verificando que a identificação de somente leitura não bloqueia controles de consulta. Contratos, matriz, permissões, histórico, integração da Cartilha e banco permanecem inalterados; a submissão institucional continua bloqueada.

**Três contadores do painel — 04/11/2026.** O painel distingue **Registros disponíveis** (consulta autorizada), **Providências de conferência** (solicitações pendentes ao APA e devoluções vigentes para ajuste pelo ARP, contadas por Registro) e **Campos obrigatórios pendentes** (soma dos incompletos ativos da pré-validação nos Registros em que o usuário é ARP com autorização de preenchimento). Início/continuação de preenchimento e alertas do fluxo nuclear permanecem nos cartões, mas não são confundidos com decisões de conferência nesse segundo contador. Zero providências não significa levantamento completo.

**INSTRUÇÃO_FORMS01_01 — Etapa B (05/11/2026):** junto ao indicador de campos obrigatórios, a seção expansível **Detalhar campos obrigatórios pendentes por Registro** mostra código, denominação, contagem e acesso ao rascunho de cada Registro com preenchimento autorizado. Utiliza os mesmos dados do total, inclusive zero e a contagem inicial de rascunhos não iniciados; nesses casos, leva à ação de início no cartão existente. Não recalcula pendências nem acrescenta consultas ou permissões. Os cartões e as providências de conferência permanecem distintos dessa distribuição. Verificação focal e regressão pertinente: **79 testes aprovados**; aceitação visual **NÃO VERIFICADA**.

O terceiro contador usa a pré-validação existente, sem incluir condicionais inativas, facultativos ou avisos informativos. Cada Registro entra uma única vez. A contagem independe de a última apresentação ter sido confirmada ou ainda estar em conferência, porque descreve o rascunho atual, não o snapshot apresentado. Para rascunhos não iniciados, calcula somente em memória a situação inicial com as mesmas respostas reaproveitadas na abertura; o cartão identifica essa condição e a consulta não cria rascunho. Registros de outros ARPs ou sem autorização efetiva de preenchimento não entram na soma. A matriz e as regras de autorização permanecem inalteradas.

**Diagnóstico da edição após conferência.** A regra vigente exige ARP atual e designação ativa de preenchedor na Secretaria responsável; autoria do último salvamento e confirmação interna não substituem essa autorização nem bloqueiam, por si, o rascunho. A consulta somente leitura ao ambiente demonstrativo confirmou permissão de Épsilon nos Registros fictícios 00001 e 00004, e ausência dessa permissão para Alfa nesses mesmos Registros. No instante da consulta, havia 14 e 21 campos pendentes, respectivamente; esses valores não são fixados na aplicação. O teste isolado de S1 devolvida → S2 confirmada comprova que Épsilon pode editar 5.1 depois da confirmação, preservando ambas as versões, enquanto Alfa recebe consulta. O bloqueio relatado na sessão manual **não foi reproduzido**, portanto sua causa permanece não determinada; não foi modificada nenhuma permissão por tentativa.

O cartão confirmado oferece ao ARP autorizado **Retomar rascunho do FORM 1**, mantendo a conta atual na URL e o destino de pergunta/bloco já existente. Trata-se de acesso ao rascunho editável, não de nova tarefa formal nem reabertura da conferência. Os cartões identificam o responsável pelo rascunho e sua quantidade de campos pendentes quando compete ao perfil conectado. Os três indicadores usam grade de três colunas e empilhamento abaixo de 700 px, sem biblioteca externa.

Verificação: **94 testes aprovados** na regressão proporcional de painel, pré-validação, identidade, permissões de consulta/edição e ciclo de conferência, incluindo quatro testes novos. A seleção abrange preservação de S1/S2 após edição posterior, rascunho não iniciado sem gravação, exclusão de outros ARPs, condicionais ativas/inativas e avisos facultativos. A regra de autorização não mudou; não foi repetida desnecessariamente a suíte completa. Permanece somente o aviso preexistente de Starlette/AnyIO.

**ACEITAÇÃO VISUAL NÃO VERIFICADA nesta entrega.** Conferir manualmente: entrar como Épsilon, abrir o Registro 00004 pelo link de retomada, confirmar `conta_id=CONTA-G1` e edição da pergunta 5.1; abrir o mesmo Registro como Alfa e confirmar somente leitura. Conferir os três totais com os cartões, incluindo rascunho não iniciado e Registro de outro ARP; repetir em tela estreita e por teclado. Caso o bloqueio reapareça, registrar a URL efetiva, o perfil e o caminho utilizado, sem mudar permissões. Não houve migração, alteração de contratos, snapshots, Cartilha ou banco demonstrativo; a submissão institucional permanece bloqueada.

**Correção focalizada do layout dos cartões — 04/11/2026.** A inspeção real reproduziu a regressão de `308c09a` nos cartões 00001 e 00004 de Épsilon: a coluna automática de ações, com dois links e uma explicação dispostos em linha, consumia cerca de 1.067 px e deixava o conteúdo com largura zero. A correção limita a coluna de ações a 16 rem e empilha seus elementos; abaixo de 700 px, preserva a coluna única existente. Não altera contagens, destinos, permissões ou regras de conferência.

Verificação desta correção: **37 testes aprovados**, abrangendo painel, três contadores e interface; o teste de layout existente também protege contra o retorno da coluna automática. Inspeção visual real de Alfa e Épsilon em larguras efetivas de **1.706 e 693 px**, com cartões legíveis, botões organizados e sem transbordamento horizontal. Foram conferidos foco por teclado e o destino de retomada do Registro 00004 com `CONTA-G1`. A conferência do CSS atualizado ocorreu na instância local de porta 8001, do mesmo checkout, pois a aba da porta 8000 conservava o estilo anterior em cache. Evidência local: `evidencias/painel_epsilon_layout_corrigido.png` (fora do Git). Essa verificação focalizada não substitui o aceite funcional das demais jornadas. Nenhuma migração ou mudança de contrato; submissão institucional bloqueada.

**Clareza de salvamento e retomada — 04/11/2026.** Os controles dos 14 blocos passam a identificar **Salvar e permanecer neste bloco** e **Salvar e avançar**; a saída protegida explicita **Salvar e voltar ao painel** e que **Sair sem salvar** descarta apenas edições locais, preservando respostas já gravadas. A orientação permanente esclarece que as respostas ficam no rascunho deste Registro LGPD, podem ser retomadas e que salvar não conclui nem submete o FORM 1. A identificação do formulário distingue a versão de trabalho das apresentações históricas imutáveis: salvar não solicita nova conferência.

Foi corrigida a repetição do aviso de sucesso na recarga: depois de apresentar o retorno positivo do salvamento integral, a interface retira somente `mensagem` e `erro` da URL, preservando a conta, a âncora e o estado de navegação. O aviso permanece visível no retorno original; erros não são descartados. Nenhuma alteração no mecanismo de persistência ou posicionamento. Os **65 testes da regressão proporcional** passaram, incluindo execução JavaScript de recarga, saída segura, falhas e navegação, persistência HTTP e preservação de snapshots após edição. A conferência pelo DOM real confirmou os textos, controles empilhados em 693 px, recarga no Bloco 5 com “Nome” preservado e descarte somente da alteração local; a retomada pelo painel manteve o destino existente (Bloco 1), sem presumir memória de pergunta entre páginas. Nenhuma gravação foi feita no banco demonstrativo. **ACEITAÇÃO VISUAL NÃO VERIFICADA:** a captura de imagem falhou; ainda conferir a legibilidade dos rodapés e do diálogo em telas larga/estreita e repetir manualmente salvar/permanecer, salvar/avançar e salvar/voltar. Contratos, matriz, permissões, Cartilha e bloqueio da submissão institucional preservados.

**Usabilidade dos Blocos 9 e 10 — 04/11/2026.** O cadastro repetível de destinatários agora aparece junto de `10.2.1`, antes de `10.3`, sem a orientação inadequada “Resposta curta”. Cada ocorrência conserva seu comando de persistência. O atalho “Salvar respostas do Bloco 10” permite gravar as categorias antes de cadastrar destinatários, sem percorrer até `10.9`; os rodapés existentes permanecem. Controles posteriores a `10.2.1` ficam associados ao formulário do bloco por HTML nativo, preservando envio, proteção de saída, foco e recuperação de respostas, sem formulários aninhados.

Para destinatário municipal identificado, unidade do catálogo e instrumento pertinente ficam em primeiro plano; a seção de informações complementares pode ser expandida, sem apagar ou desabilitar valores anteriores. Outras categorias e modos mantêm essa seção aberta. A pré-validação vigente ainda exige instrumento para destinatário municipal identificado e não exige CNPJ nessa categoria; dispensar o instrumento requer decisão específica, não aplicada neste ajuste. Não foi criada uma hierarquia nova de Secretarias/unidades. A redação de `10.1` esclarece envio e acesso dentro ou fora da Prefeitura. Em `9.1`, os rótulos usam “Servidor com acesso autorizado”, distinguindo acesso aos dados do papel de APA; os valores canônicos persistidos permanecem intactos.

Verificação: **69 testes distintos aprovados na cobertura focalizada e regressão proporcional**, incluindo duas unidades municipais fictícias, recuperação das ocorrências, respostas antigas, controles associados, condições, navegação, saída segura, consulta, snapshots e vínculos da Cartilha. Uma expectativa antiga de contagem foi atualizada para distinguir os 14 rodapés do atalho de `10.2.1`, e seu arquivo foi reexecutado. Inspeção visual focalizada em larguras efetivas de 1.706 e 693 px confirmou a disposição do componente; navegação por Tab alcançou “Adicionar destinatário” e não houve transbordamento horizontal na largura estreita. Evidência local: `evidencias/bloco10_destinatarios_reposicionados.png` (fora do Git). Não houve gravação na demonstração. **Aceitação funcional visual completa ainda pendente:** cadastrar e recarregar duas ocorrências municipais, alternar categorias/modos e conferir o destino direto de `10.2.1` no uso manual. Contratos, matriz, permissões, histórico, Cartilha e bloqueio da submissão institucional preservados; nenhuma migração.

**Jornada de cadastro do Bloco 10 — correção subsequente, 04/11/2026.** O salvamento preparatório junto de `10.2.1` foi retirado. As categorias selecionadas em `10.2` ficam disponíveis no editor imediatamente, antes de gravar. Salvar/permanecer ou salvar/avançar guarda as respostas e as ocorrências preenchidas; incluir, atualizar ou remover um destinatário também preserva as demais alterações da página antes de navegar. Para uma segunda ocorrência, o servidor utiliza **Salvar e incluir este destinatário** e abre novamente **Adicionar destinatário**. Essa é a alternativa mínima adotada: não há uma lista de múltiplas inclusões locais nem uma nova transação agregada.

A interface reutiliza a fila de comandos já usada na saída segura, gravando respostas controladoras antes das ocorrências, com as chaves de idempotência e versões retornadas pelo servidor. Não há salvamento automático. Falhas mantêm a página e as edições não confirmadas; gravações anteriores confirmadas permanecem salvas. Uma inclusão já confirmada fica protegida contra reinclusão enquanto a fila não termina. Remoção continua sendo ato explícito com histórico. O destino após operações de destinatários é `10.2.1`, com foco; salvar/avançar mantém o Bloco 11 como destino. A mensagem de sucesso não se repete como nova gravação na recarga. A coordenação depende de JavaScript; não representa atomicidade entre comandos distintos e não muda contratos, domínio, banco ou matriz.

**Instrumento municipal — decisão pendente.** A regra atual em `pre_validacao_form1_integral.py` exige `unidade_id` e `instrumento` para destinatário municipal identificado, sem CNPJ. O contrato candidato, no item de destinatários estruturados, prevê pendências de instrumentos, mas não fundamenta especificamente a exigência universal para toda circulação entre Secretarias. Identificação institucional é a unidade do catálogo; fundamento normativo é a referência que ampara a circulação; contrato é apenas uma possível espécie de instrumento e não deve ser presumido entre Secretarias. Proposta para decisão posterior: definir expressamente em quais situações municipais basta a identificação e em quais é necessária referência normativa ou instrumento específico, versionando a regra e seus testes. Nada foi dispensado neste ajuste; rascunhos continuam aceitando ausência de instrumento, sinalizada na pré-validação.

Verificação: **65 testes aprovados na regressão proporcional**, incluindo jornada HTTP de duas ocorrências, edição, remoção e histórico, preservação de outros blocos, negativas de autorização, concorrência, rollback, idempotência, falhas de conexão/recusa, saída, navegação e Cartilha. Após proteção adicional contra reinclusão em falha parcial, os **cinco testes de saída e jornada foram reexecutados e aprovados**. No navegador conectado exclusivamente ao banco `_teste`, foram verificados salvamento conjunto pelo rodapé, recarga com duas ocorrências, atualização, remoção, respostas preservadas, URL e foco em `10.2.1`. Inspeção focalizada em larguras efetivas de 1.706 e 693 px e foco por Tab; evidência local `evidencias/jornada_destinatarios_bloco10.png`, fora do Git. Não houve gravação na demonstração. A aceitação final pelo responsável funcional continua separada dessas verificações.

Roteiro mínimo de aceite: selecionar uma categoria nova em `10.2`, preencher o destinatário sem salvar antes e salvar pelo rodapé; recarregar; incluir uma segunda Secretaria, alterar uma ocorrência e remover a outra; confirmar os dados restantes e o histórico. Repetir salvar/avançar, saída com edições pendentes e navegação a `10.2.1`, em tela estreita e por teclado. A submissão institucional permanece bloqueada.

**Categoria do destinatário — ajuste focalizado de 04/11/2026.** Em `10.2.1`, o rótulo passou a ser **Categoria deste destinatário**. Uma única categoria substantiva marcada em `10.2` é preenchida automaticamente na ficha nova; várias categorias exigem escolha entre as marcadas; nenhuma categoria (inclusive apenas “A confirmar”) exige responder `10.2` antes de incluir. A sugestão automática, sozinha, não torna uma ficha vazia pendente de gravação nem cria uma ocorrência ao salvar o bloco. O comando explícito de inclusão continua admitindo rascunho incompleto. A sugestão de uma ficha ainda intocada acompanha a seleção; valores escolhidos ou associados a dados já digitados são preservados para revisão.

Uma categoria retirada de `10.2` permanece identificável no editor existente, com alerta e impedimento de envio daquela ocorrência incompatível, sem reclassificação automática. O salvamento do bloco mantém a regra anterior: ocorrências que perderam aplicabilidade saem da visão ativa e permanecem no histórico. Contratos, matriz, autorização e exigência do instrumento municipal não foram alterados. A submissão institucional continua bloqueada.

Verificação deste ajuste: **66 testes aprovados na regressão proporcional**; após a proteção final de inclusões já confirmadas, **seis testes focais novamente aprovados**. Cobertura de categoria única/múltipla/ausente, preservação de valores e histórico, inclusão explícita, prevenção de fichas vazias involuntárias, edição/remoção, falhas, autorização, concorrência e idempotência. No navegador do ambiente `_teste`, foram conferidos seleção automática, mudança para múltiplas/nenhuma categoria, salvamento sem inclusão involuntária, inclusão com recarga, foco por Tab e apresentação focalizada em 1.706 e 693 px sem transbordamento horizontal. Evidências locais em `evidencias/categoria_destinatario_larga.png` e `evidencias/categoria_destinatario_estreita.png` (fora do Git). Isso não representa aceitação visual integral pelo responsável funcional. Roteiro de aceite: repetir essas escolhas, identificar a unidade, salvar/recuperar e retirar uma categoria já utilizada, conferindo o alerta e a preservação histórica.

### Política e Matriz de Obrigatoriedade — FORM 1 Integral

A obrigatoriedade é definida de forma declarativa e campo a campo. A matriz versionada [`MATRIZ-F1-REV13-OBR-v1`](docs/planejamento/MATRIZ_CAMPOS_FORM1_REV13.md) permanece como base integral e permite consultar os **128 identificadores**, sua etapa, classificação, condição de exibição e decisões pendentes. O recorte funcional autorizado no Incremento 8V é projetado por deltas identificados como [`POLITICA-F1-REV13-P0-8V-v1`](docs/planejamento/POLITICA_RESTRITA_FORM1_REV13_8V.md), sem editar a matriz v1 nem ativar integralmente a candidata v2-8U. O README não reproduz as 128 linhas para evitar cópias independentes.

| Classificação | Efeito na futura submissão integral |
|---|---|
| Essencial, somente leitura | Deve vir de fonte institucional confiável; não admite digitação livre de identidade. |
| Metadado institucional não bloqueante, somente leitura | `0.2` e `0.3`; utiliza fonte confiável quando disponível, mas a ausência não gera pendência. |
| Obrigatória essencial | Deve estar respondida quando o campo for sempre visível. |
| Obrigatória condicional | Deve estar respondida somente quando sua condição estiver ativa. |
| Facultativa | Sua ausência não bloqueia a submissão. |

Na seção **“Pendências antes da futura submissão”**, as perguntas seguem a sequência canônica da matriz, inclusive condicionais, complementos de “Outro”, participantes repetíveis e destinatários de `10.2.1`. A ordenação preserva o conteúdo e a identificação de cada ocorrência, sem alterar obrigatoriedade, contagens ou respostas salvas. Assim, uma pendência de `10.2.1` precede `10.3`, mesmo quando `10.2` já está respondida.

As três fases aplicam regras diferentes:

1. **Abertura:** cria e identifica o Registro, define a Secretaria e as responsabilidades APA/ARP; não exige o preenchimento dos 128 identificadores.
2. **Rascunho:** pode permanecer incompleto. Campos vazios e `A confirmar` não impedem salvar e retomar; valores informados continuam sujeitos aos catálogos, à autorização, à idempotência e ao controle de versão. Quando uma condição deixa de valer, a resposta dependente sai do conjunto ativo sem ser apagada: fica no histórico inativo, com a versão da mudança. Um envio forjado para ramo inativo é recusado.
3. **Submissão integral:** a futura validação calculará os campos ativos e exigirá todos os essenciais e condicionais ativos. Campo oculto ou condicional inativo e campo facultativo não bloquearão. Essa submissão ainda não está implementada.

`A confirmar` é uma pendência explícita, não ausência de resposta. Somente pode ser usado onde a REV13 o oferece e, na submissão, não satisfará campo essencial ou condicional ativo. Em campo facultativo poderá permanecer, mas deverá ser sinalizado para confirmação. Desde o 8V, sua exclusividade é aplicada na interface e no domínio a toda seleção múltipla que ofereça essa alternativa. `Não se aplica` também só pode ser usado nos catálogos em que estiver previsto (`3.4.1`, `13.1` e `13.4`); isoladamente é resposta conclusiva conforme a aplicabilidade da matriz, mas não pode coexistir com alternativa factual nem com `A confirmar`. Rascunhos e snapshots legados não são normalizados silenciosamente.

Uma alteração futura de obrigatoriedade deverá ser feita primeiro na matriz central, com nova versão e testes. Interface, validações e documentação derivada deverão apontar para a mesma versão. A política restrita 8V não libera a submissão: ela torna `0.2` e `0.3` não bloqueantes e impede novas combinações contraditórias no rascunho, preservando integralmente o histórico anterior.

**Auditoria do Incremento 7.** A conferência entre catálogo, matriz e implementação encontrou correspondência dos 128 identificadores: 3 essenciais somente leitura, 25 obrigatórios essenciais, 69 obrigatórios condicionais, 4 facultativos pela REV13 e 27 facultativos nesta proposta. O relatório original está em [`AUDITORIA_MATRIZ_F1_REV13_INCREMENTO_7.md`](docs/planejamento/AUDITORIA_MATRIZ_F1_REV13_INCREMENTO_7.md). Na Etapa B do Incremento 7C, a decisão F1-D05 foi consolidada para os **38 contextos** com `Outro`, `Outra` ou equivalente: complemento independente de até 200 caracteres, aceito incompleto no rascunho, consultado pela pré-validação e preservado em histórico quando desativado. Participantes repetíveis e perguntas que reutilizam o catálogo 5.1 não compartilham complementos. O item `2.1` confirmado pelo APA permanece somente leitura para o ARP. A exclusividade visual imediata de `A confirmar` foi aplicada apenas ao item `5.1`, mantendo a validação do domínio. A regressão aprovou **383 de 383 testes**, sem nova migração. A submissão continua bloqueada: `0.2` e `0.3` não possuem fonte institucional confiável, F1-D06 e a condição de `10.2.1` seguem pendentes, e falta o marco formal de liberação. Nenhum comportamento do contrato 2 foi alterado.

**Classificação informativa do catálogo 5.1 — Etapa C do Incremento 7C.** A matriz versionada `F1-CLASS-5.1-v1` cobre as 35 alternativas: 19 `PESSOAL_COMUM`, 9 `SENSIVEL` e 7 `AVALIAR_CONTEXTO`. Ela é fixa, somente para leitura e reutilizada em `5.1`, `4.2.5.1`, `6.2.2`, `9.2.2` e `10.4`; não integra as respostas gravadas pelo servidor. `Outro` aparece como **Pendente de avaliação** e `A confirmar` como **Pendente de identificação**. Alertas informam que dado comum não significa risco baixo e que conteúdo ou contexto podem revelar informação sensível. O enquadramento relativo a povos ciganos/Roma e as situações de revelação indireta permanecem sujeitos a validação jurídica. Não foi criada classificação automática de risco ou análise contextual, e a sinalização não substitui a hipótese legal do FORM 2 nem a avaliação de riscos do FORM 3. A regressão aprovou **389 de 389 testes**, sem nova migração. A submissão integral permanece bloqueada.

**Destinatários estruturados — Etapa D do Incremento 7C.** O item canônico `10.2.1` agora usa, no contrato candidato 3, ocorrências repetíveis vinculadas às categorias concretas marcadas em `10.2`. A estrutura distingue destinatário identificado, requisição eventual e situação ainda não determinável; unidades municipais vêm do catálogo institucional, e empresas, entidades, órgãos externos e meios de publicação possuem atributos próprios. O rascunho pode permanecer incompleto, enquanto a pré-validação consultiva aponta por categoria e ocorrência a ausência de identificação, CNPJ fictício, instrumento, fundamento ou justificativa. `A confirmar` não cria destinatário artificial. Alterações e remoções preservam a versão anterior no histórico inativo, com idempotência, controle de concorrência, autoria, evento e lacre. Texto livre legado é exibido sem conversão automática e exige revisão humana. Nenhuma migração SQL foi necessária: as ocorrências ficam no envelope JSON versionado. A regressão aprovou **398 de 398 testes**. A submissão integral continua bloqueada, e a futura aprovação humana das justificativas e dos instrumentos permanece uma decisão institucional.

**Navegação integral — Incremento 8A.** As quatro etapas visuais estão habilitadas para consulta e, conforme as permissões existentes, edição dos 14 blocos no mesmo rascunho. A mudança de etapa preserva o conteúdo já carregado, a etapa escolhida na sessão do navegador e todas as regras de autorização e condicionamento no servidor. A pré-validação continua apenas consultiva e não existe ação de submissão integral. A regressão aprovou **399 de 399 testes**, sem migração de banco ou alteração dos contratos 2 e 3.

**Ensaio funcional e preparação da submissão — Incremento 8B.** Uma jornada reproduzível com massa exclusivamente fictícia exercita abertura pelo APA, confirmação de continuidade institucional, designação de ARP distinto, preenchimento e retomada dos 14 blocos, condições, participantes e destinatários repetíveis, canais históricos, autoria e pré-validação consultiva. O ensaio confirma que fechar e reabrir a interface preserva o mesmo rascunho e que nenhuma ação de submissão integral está disponível. O desenho técnico da futura submissão, ainda bloqueada, está em [`docs/planejamento/ESPECIFICACAO_SUBMISSAO_FORM1_INTEGRAL.md`](docs/planejamento/ESPECIFICACAO_SUBMISSAO_FORM1_INTEGRAL.md); ele separa os componentes técnicos das decisões institucionais sobre identidade funcional, matriz, liberação e competência de validação.

**Infraestrutura técnica — Incremento 8C.** O domínio pode preparar internamente um snapshot imutável e versionado do contrato candidato 3, separado das versões do FORM 1 sintético. O snapshot preserva envelope REV13, origem do rascunho, canais históricos, autoria, texto canônico e lacre; comando, evento, auditoria e projeção são atômicos, idempotentes e protegidos por versão lida. Não existe rota, botão ou transição de submissão, e o snapshot declara explicitamente `submissao_habilitada: false`. A migração 17 é não destrutiva e restrita à nova projeção. A submissão continua dependente das decisões institucionais já registradas.

### Como o FORM 1 evita nomes de titulares

O FORM 1 sintético descreve o tratamento, não as pessoas. Em vez de digitar nomes, o servidor seleciona categorias como **Contribuinte**, **Servidor público** ou **Estudante**. O mesmo vale para categorias de dados e destinatários de compartilhamento.

As categorias permitem **seleção múltipla**, mas isso não significa marcar todos os papéis que uma pessoa exerce na vida. O servidor marca somente os papéis pertinentes ao serviço, processo ou atividade que está sendo documentado. Uma pessoa que trabalha na Prefeitura, paga IPTU e utiliza a farmácia de alto custo aparece como **Servidor público** no tratamento funcional, **Contribuinte** no tratamento tributário e **Cidadão usuário de serviço público** no atendimento farmacêutico. Duas ou mais categorias são marcadas juntas apenas quando o mesmo tratamento realmente alcança esses diferentes papéis.

```mermaid
flowchart TD
    O["Serviço, processo<br/>ou atividade"] --> P{"O papel é relevante<br/>neste tratamento?"}
    P -- "sim" --> M["Marcar a categoria"]
    P -- "não" --> N["Não marcar"]
    M --> C["Sistema guarda<br/>somente códigos conhecidos"]
    X["Texto livre ou<br/>código desconhecido"] --> R["Submissão recusada"]
```

A única descrição livre deste contrato é a finalidade, limitada a 500 caracteres e acompanhada da orientação de não informar nomes, CPF, matrícula ou qualquer outro dado pessoal. Se uma categoria estiver ausente, ela deve ser incluída pela governança; não existe a opção “Outro” com texto livre. A relação completa está no [Contrato do FORM 1 sintético](docs/arquitetura/CONTRATO_FORM1_SINTETICO.md).

### Orientação operacional: retomar o preenchimento depois

Ao retornar no dia seguinte — ou depois de fechar o navegador e abrir novamente — o servidor deve encontrar o FORM 1 no estado **Em preenchimento**, com o conteúdo do último I2 (**Salvar**) confirmado pelo sistema. O Registro continua **Em andamento** até que o formulário seja submetido.

```mermaid
flowchart TD
    A["Servidor retorna"] --> B["Carregar último I2"]
    B --> C["FORM 1<br/>Em preenchimento"]
    C --> D{"Há salvamento<br/>mais recente?"}
    D -- "não" --> E["Continuar preenchendo"]
    D -- "sim" --> F["Recarregar antes<br/>de salvar"]
```

Na futura tela, a retomada deve seguir estas diretrizes:

- mostrar o conteúdo do último salvamento confirmado, o número do rascunho, a data, a hora e a pessoa que salvou;
- informar claramente que texto apenas digitado, mas ainda não salvo, não foi preservado — o motor atual não possui salvamento automático;
- nunca deixar uma tela antiga sobrescrever silenciosamente uma alteração mais nova;
- se outra pessoa tiver salvado durante o intervalo, recusar o salvamento desatualizado e orientar o servidor a recarregar o formulário;
- depois da submissão pelo I3, abrir a versão preservada para consulta e não apresentar o FORM 1 como um rascunho livremente editável.

Esse comportamento está implementado e testado no motor, no banco e no primeiro corte da interface. A tela atual mostra o número do rascunho e a pessoa responsável pelo último salvamento; exibir também data e hora em linguagem simples permanece como aprimoramento da interface.

### O que acontece quando o FORM 1 é enviado para validação

```mermaid
flowchart TD
    A["Registro: Em andamento<br/>FORM 1: Em preenchimento"]
    B["Registro: Em validação<br/>FORM 1: Pronto para validação<br/>Versão 1 preservada"]
    C["Registro: Em andamento<br/>FORM 1: Em preenchimento<br/>Versão 1 preservada"]
    D["Registro: Em validação<br/>FORM 1: Pronto para validação<br/>Versões 1 e 2 preservadas"]
    E["Análise ativa<br/>I4 fica bloqueado"]

    A -- "I3 Submeter<br/>+ G2 automático" --> B
    B -- "I4 Retirar<br/>+ G3 automático" --> C
    C -- "I2 Corrigir<br/>I3 Submeter novamente" --> D
    B -. "I13 Iniciar análise" .-> E
```

Enquanto o FORM 1 está **Em preenchimento**, ele é um rascunho: uma pessoa autorizada como `preenchedor` pode salvá-lo várias vezes pelo I2. Cada salvamento aumenta o número do rascunho, para que uma tela antiga não sobrescreva silenciosamente um conteúdo mais novo.

Ao acionar o I3 (**Submeter**), o sistema faz o seguinte:

1. Confirma que a conta está ativa e que a pessoa possui autorização de `preenchedor` na Secretaria responsável.
2. Confere se o rascunho ainda é a versão que a pessoa leu e se o seu lacre corresponde ao conteúdo guardado.
3. Verifica os campos mínimos do FORM 1 sintético: finalidade, categorias de titulares, categorias de dados e compartilhamentos; as categorias devem usar códigos conhecidos.
4. Compara essas informações com as versões mais recentes dos outros Registros. Uma coincidência gera um **alerta para análise humana**, mas não bloqueia automaticamente a submissão.
5. Tira uma “fotografia” do rascunho e a guarda como **Versão 1** — ou Versão N nas submissões futuras. Essa versão não pode ser editada nem apagada, inclusive por alteração direta no banco.
6. Grava o I3 na cadeia do Instrumento e, como consequência automática, grava o G2 na cadeia do Registro.
7. Deixa o FORM 1 **Pronto para validação** e o Registro **Em validação**.

Esses passos formam uma única operação: se qualquer parte falhar, nenhuma delas fica gravada pela metade. Repetir exatamente o mesmo pedido também não cria outra versão. Se duas pessoas tentarem submeter simultaneamente, somente uma submissão é aceita.

> **Importante:** “submetida” ainda não significa “validada”. Depois do I3, a versão foi preservada para exame, mas `versao_vigente_id` continua vazia. Somente o I5, depois de uma análise ativa, torna essa versão vigente.

#### E se o preenchedor perceber um erro antes da análise?

Enquanto ninguém tiver iniciado a análise pelo I13, uma pessoa autorizada como `preenchedor` pode usar o I4 (**Retirar da validação**). A Versão 1 permanece intacta no histórico, mas o FORM 1 volta a **Em preenchimento** e o G3 automático devolve o Registro a **Em andamento**. O rascunho pode então ser corrigido pelo I2; ao submeter novamente, o sistema cria a Versão 2, sem substituir nem apagar a anterior.

O I4 também é uma operação única com o G3: os dois eventos e as duas mudanças de estado são gravados juntos ou são desfeitos juntos. Depois que o I13 iniciar a análise, a retirada deixa de ser permitida; qualquer correção deverá seguir o percurso formal de devolução.

### O que acontece quando alguém inicia a análise

O I13 não valida nem devolve o formulário. Ele apenas registra que uma pessoa autorizada assumiu a análise de uma versão específica. Neste texto, **agente** é a pessoa que atua no processo; **analista** é apenas o nome técnico do papel que autoriza essa pessoa a exercer a função de análise naquele momento.

```mermaid
flowchart TD
    S["Pedido para iniciar a análise"] --> P{"O agente possui o papel<br/>técnico de analista?"}
    P -- "não" --> N["Pedido recusado<br/>e tentativa auditada"]
    P -- "sim" --> A{"É a mesma pessoa<br/>que submeteu a versão?"}
    A -- "sim" --> N
    A -- "não" --> V{"É a versão mais recente<br/>e ainda está sem análise?"}
    V -- "não" --> N
    V -- "sim" --> OK["I13 gravado<br/>responsável vigente definido<br/>I4 bloqueado"]
```

A segregação é feita pela **pessoa**, e não pelo nome da conta. Portanto, quem submeteu pela conta A1 não pode trocar para a conta A2 e analisar o próprio trabalho. O sistema também impede que dois agentes assumam simultaneamente a mesma versão: somente o primeiro pedido válido cria a análise; o outro é recusado e auditado.

O FORM 1 continua **Pronto para validação** e o Registro continua **Em validação**, porque iniciar a análise não decide o resultado. A análise fica ligada à versão e mantém um único responsável vigente.

#### Como funciona a troca do agente responsável

O I14 permite que uma pessoa com competência de validador transfira a análise para outro agente autorizado a exercer o papel técnico de analista. A troca não apaga quem iniciou a análise nem altera eventos anteriores:

```mermaid
flowchart LR
    A["I13<br/>Análise iniciada por B"] --> B["Responsável atual: B"]
    B -- "I14 reatribuir" --> C["Responsável atual: F"]
    A -. "autoria preservada" .-> C
```

O pedido informa o responsável que aparecia na tela. Se outra pessoa já tiver feito uma reatribuição, o sistema pede para recarregar em vez de sobrescrever a mudança. O novo responsável precisa estar ativo, estar autorizado para a função de análise na unidade e não pode ser quem submeteu a versão.

### O que acontece quando o agente responsável devolve

#### Guia rápido dos procedimentos P

A letra **P** identifica os atos praticados sobre uma **Pendência**. Ela não significa uma nova espécie de formulário: representa a providência que precisa ser acompanhada até ter uma resposta e uma decisão.

| Procedimento | Em linguagem simples | Quem atua | Resultado |
|---|---|---|---|
| **P1 — Criar** | Abre a pendência: automaticamente na devolução do I6 ou por um agente da unidade de origem no percurso intersecretarial | Sistema ou agente designado da origem | Pendência **Aberta** na fila da unidade destinatária |
| **P2 — Assumir** | Um agente autorizado aceita cuidar da providência | Agente autorizado da unidade de destino | Pendência **Em atendimento** com responsável nominal |
| **P3 — Responder** | Na correção, entrega e lacra o rascunho; na participação, registra entrada, operações, saída, interfaces e evidências | Agente que assumiu | Pendência **Respondida** e conteúdo exato lacrado |
| **P4 — Aceitar** | Confirma que a resposta apresentada é suficiente | Instância validadora na correção ou agente designado da unidade de origem na participação | Pendência **Encerrada** e lacre aceito |
| **P5 — Devolver resposta** | Informa, com motivo, que a correção ainda é insuficiente | Instância validadora, com segregação | Mesma pendência **Devolvida para complementação** |
| **P6 — Retomar** | Reabre o trabalho para complementar a correção | Agente responsável pela pendência | Pendência volta a **Em atendimento** e a edição é liberada |

No M1a, P5 e P6 são usados somente nesta pendência de correção criada pelo I6. O uso geral desses procedimentos em outros tipos de pendência pertence à PoC ampliada.

Quando a versão tem uma lacuna ou inconsistência, o responsável vigente pela análise pode executar I6 com um motivo. O sistema realiza três registros inseparáveis:

```mermaid
flowchart TD
    I6["I6<br/>Devolver versão"] --> P1["P1 automático<br/>Criar pendência"]
    P1 --> G3["G3 automático<br/>Recalcular Registro"]
    G3 --> R["Registro<br/>Em andamento"]
    G3 --> F["FORM 1<br/>Devolvido para ajuste"]
```

A Versão N continua intacta. A análise daquela versão é encerrada e a pendência nasce **Aberta**, bloqueando uma nova submissão. Ela é enviada para a unidade responsável pelo preenchimento, e não diretamente para uma pessoa: P2 registra qual agente assumiu a providência.

O rascunho também não é liberado automaticamente pelo I6. I7 marca o início formal do ajuste. Se I6, P1 ou G3 falhar, a operação inteira é desfeita; repetir o mesmo pedido não cria outra pendência.

#### Como a pendência sai da fila e chega ao agente

P2 e I7 são dois atos separados. Primeiro, um agente autorizado da unidade assume a pendência; somente depois ele inicia o ajuste:

```mermaid
flowchart LR
    A["Pendência<br/>Aberta"] -- "P2 assumir" --> E["Em atendimento<br/>Responsável definido"]
    E -- "I7 iniciar ajuste" --> F["FORM 1<br/>Em preenchimento"]
    F --> S["I2<br/>Salvar correção"]
```

Se duas pessoas tentarem assumir ao mesmo tempo, somente a primeira confirmação vale. O I7 confere que o pedido veio da mesma pessoa que assumiu a pendência, cria um novo rascunho copiando a versão devolvida e mantém a pendência **Em atendimento** até a resposta P3.

#### Como a correção é entregue sem mudar durante a conferência

Depois de corrigir e salvar, o agente que assumiu a pendência usa o P3 para apresentar a resposta. O sistema não guarda apenas a frase "corrigido": ele registra o **lacre do conteúdo exato** que está sendo entregue.

```mermaid
flowchart LR
    A["I2<br/>Correção salva"] --> P["P3<br/>Apresentar resposta"]
    P --> L["Lacre do rascunho<br/>registrado"]
    L --> R["Pendência<br/>Respondida"]
    R --> B["Novos I2 bloqueados<br/>até a decisão"]
```

Em termos práticos, é como colocar a correção em um envelope lacrado: a pessoa responsável pela análise examina exatamente aquilo que foi apresentado. Uma tela antiga não consegue responder por cima de uma gravação mais nova; dois cliques simultâneos produzem uma única resposta; e qualquer falha desfaz a operação inteira.

#### O que acontece com o envelope da correção

Uma pessoa autorizada da instância validadora, diferente de quem submeteu o formulário, escolhe um dos dois caminhos:

```mermaid
flowchart TD
    R["Pendência Respondida<br/>rascunho congelado"] --> D{"A correção é suficiente?"}
    D -- "sim · P4" --> E["Pendência Encerrada<br/>lacre aceito"]
    E --> I["I3 permitido somente<br/>com o mesmo lacre"]
    I --> V["Versão 2 imutável"]
    D -- "não · P5 com motivo" --> C["Mesma pendência<br/>Devolvida para complementação"]
    C -- "P6 retomar" --> A["Em atendimento<br/>edição liberada"]
    A -- "I2 + novo P3" --> R
```

O P5 não abre outra pendência e não apaga a primeira resposta: tudo permanece no histórico. O P6 apenas devolve a pendência ao agente responsável e libera o rascunho. Se alguém alterar o conteúdo depois do P4, o I3 percebe que o lacre mudou e recusa a submissão; é necessário apresentar e aceitar a correção adequada.

#### Pendências e próximas ações da tela inicial

Na interface, o servidor vê **O que precisa da sua atenção**. Tecnicamente, esses avisos são flags: não são opções de múltipla escolha nem caixas gravadas separadamente. O sistema as calcula sempre que a tela é carregada, conforme os papéis do agente e o estado real das pendências:

```mermaid
flowchart TD
    A["Pendência aberta"] --> C["Atenção<br/>Correção solicitada"]
    A --> B["Bloqueio<br/>Submissão bloqueada"]
    P["P2 confirmado"] --> V["Próxima ação<br/>Atribuída a você"]
    P --> B
    R["P3 respondida"] --> D["Validador<br/>Resposta aguardando decisão"]
    X["P5 devolvida"] --> N["Agente responsável<br/>Complementação solicitada"]
    X --> B
```

Assim, uma mudança no workflow aparece imediatamente na tela e não existe o risco de uma flag antiga contradizer o estado real. Um agente de outra unidade não recebe a correção na sua fila; quem assumiu recebe as ações de ajuste e complementação, enquanto a instância validadora recebe a resposta que precisa decidir.

#### O primeiro corte da interface

Ao abrir a aplicação, escolhemos uma matrícula **fictícia** para simular o agente. Isso ainda não é o login definitivo: é uma maneira transparente de demonstrar os papéis da PoC. Em produção, o servidor deverá informar matrícula e senha individual; a Prefeitura validará a credencial e fornecerá a identidade funcional necessária. A plataforma não armazenará senha na PoC nem improvisará uma integração direta com o banco de pessoal.

Depois da identidade vem o contexto do trabalho. Antes de iniciar o FORM 1, o Agente Público Autorizado responsável pelo Registro seleciona primeiro a Secretaria dentro de seu alcance institucional. Em seguida, escolhe se mapeará um serviço, processo ou atividade do catálogo e seleciona o contexto de atuação. O G1 então cria o Registro, o ciclo 1 e o FORM 1 **Não iniciado**:

```mermaid
flowchart LR
    M["Matrícula fictícia"] --> U["Secretaria responsável<br/>autorizada"]
    U --> T{"Serviço, processo<br/>ou atividade?"}
    T --> O["Item do catálogo"]
    O --> C["Contexto"]
    C --> G["G1<br/>Registro + FORM 1"]
```

Na tela inicial, **Criar novo Registro LGPD** apenas abre essa etapa de preparação. Nenhum Registro é criado pelo primeiro clique. A gravação ocorre somente quando o agente confirma Secretaria, tipo, item do catálogo e contexto no botão **Confirmar e criar Registro LGPD**.

O nome do objeto não é digitado livremente: vem do catálogo oficial. A Secretaria responsável cria e mantém o Registro e aparece primeiro para delimitar o contexto institucional. Na implantação municipal, ela será selecionada em lista fechada das 18 Secretarias; departamentos e setores poderão executar partes do trabalho, e outras Secretarias poderão participar, sem transferência automática da responsabilidade. O contrato completo está em [Identidade do agente e contexto inicial](docs/arquitetura/CONTRATO_IDENTIDADE_E_CONTEXTO_INICIAL.md).

Nesta PoC, o catálogo institucional está limitado às **18 Secretarias da Administração Direta**. O Hortoprev não será tratado: por ser autarquia da Administração Indireta, fica fora do recorte aprovado para esta demonstração.

Os nomes das 18 Secretarias são metadados institucionais públicos e aparecem como no portal municipal; agentes, matrículas, designações, serviços e Registros permanecem fictícios. O catálogo não concede autorização: na PoC nuclear, a criação fica disponível a quem possui a designação técnica `responsavel_registro`, enquanto o preenchimento exige `preenchedor`. O Agente Público Autorizado responsável pelo Registro pode possuir ambas; outro servidor autorizado pode possuir somente `preenchedor` e colaborar no FORM 1.

O painel procura os Registros da unidade do agente e também aqueles que chegaram até ele por uma pendência institucional ativa. Na interface, essa seção recebe o nome **Mapeamentos disponíveis para você**. “Disponível” significa que o agente pode consultar o Registro por sua designação institucional ou por participação vigente; não significa que seja proprietário do objeto nem que possa executar qualquer ato.

```mermaid
flowchart LR
    A["Conta fictícia escolhida"] --> I["Identifica pessoa,<br/>papéis e unidades"]
    I --> E{"Registro está<br/>no alcance?"}
    E -- "sim" --> P["Painel mostra mapeamento<br/>e avisos pertinentes"]
    E -- "não" --> N["Consulta negada"]
    N --> U["Tentativa registrada<br/>na auditoria"]
```

Se o agente puder consultar dez Registros, os dez aparecerão na lista. Ele abre individualmente o serviço, processo ou atividade que deseja examinar. A lista não é seleção múltipla: situação é calculada pelo workflow; cada Registro possui uma Secretaria responsável e um contexto de atuação. Seleção múltipla ocorre dentro do FORM 1 somente onde a natureza da pergunta admite várias categorias, como titulares, dados e compartilhamentos.

> 💭 **Hipótese para decisão futura — visão de coordenação.** Além do painel operacional de cada servidor, a Prefeitura poderá avaliar um dashboard agregado com cobertura por Secretaria, objetos por situação, FORMs pendentes, validações, pendências intersecretariais, medidas abertas e tempo desde a última revisão. Hospedagem e administração técnica pela T.I. não atribuem automaticamente a ela a coordenação funcional do conteúdo LGPD; papel, indicadores, alcance e permissões desse dashboard ainda precisam de decisão institucional e não são requisito implementado da PoC nuclear.

No detalhe do Registro, o agente com autorização de `preenchedor` já pode iniciar o FORM 1 pelo I1 e salvar o rascunho pelo I2. A finalidade possui espaço limitado para uma descrição sem dados pessoais; titulares, dados e compartilhamentos aparecem como opções fechadas, sem campo “Outro”.

```mermaid
flowchart LR
    R["Registro aberto"] --> I1["I1<br/>Iniciar preenchimento"]
    I1 --> V1["Rascunho 1<br/>vazio"]
    V1 --> T["Agente preenche<br/>e seleciona categorias"]
    T --> I2["I2<br/>Salvar com a versão lida"]
    I2 --> V2["Rascunho seguinte<br/>lacrado"]
    A["Tela antiga"] -. "versão não confere" .-> N["Salvamento negado<br/>conteúdo novo preservado"]
```

Em linguagem simples, cada salvamento aumenta o número do rascunho. Se duas telas tentarem salvar o mesmo número, apenas a primeira vence; a segunda recebe a orientação para recarregar. O HTML não decide essa regra: ele envia o pedido para as funções de domínio já testadas. A submissão I3 e as decisões posteriores ainda não foram ligadas à interface.

### O Registro permanece com a Secretaria responsável

O Registro não é “enviado” nem transferido sempre que outra pessoa precisa atuar. **Planejamento Urbano e Gestão Estratégica continua sendo a Secretaria responsável**; o que circula são tarefas, versões para análise e pendências de participação. Essa distinção evita perder a responsabilidade institucional e preserva uma única trilha de auditoria.

| Situação | O que acontece | O que não acontece |
|---|---|---|
| Outro agente da mesma Secretaria precisa atuar | O agente autorizado recebe ou assume a próxima ação conforme seu papel | O Registro não muda de Secretaria |
| O FORM 1 é submetido para validação | A versão segue para análise; I13 define o responsável e I14 permite reatribuir a análise | O analista não se torna proprietário do Registro |
| Outra Secretaria precisa colaborar | A Secretaria responsável cria uma pendência de participação; o destino assume, responde e devolve evidências | O destino não edita o FORM 1 nem assume o Registro |
| Seria necessário mudar a Secretaria responsável | Exige decisão institucional e percurso próprio, ainda não implementado | A troca não pode ser feita informalmente por um agente |

```mermaid
flowchart TD
    R["Registro permanece em<br/>Planejamento"]
    R --> A["Outro agente de Planejamento<br/>atua conforme seu papel"]
    R --> V["Versão do FORM 1<br/>segue para análise"]
    R --> P["Pendência solicita participação<br/>de outra Secretaria"]
    A -. "não transfere" .-> R
    V -. "não transfere" .-> R
    P -. "resposta e evidências retornam" .-> R
```

Na interface, as expressões operacionais serão **“Solicitar participação de outra Secretaria”** e **“Atribuir próxima ação a outro agente”**, evitando o rótulo ambíguo “Enviar Registro”. O M1a já implementa a participação intersecretarial e a reatribuição da análise; o repasse interno formal da responsabilidade pelo preenchimento e as regras completas de substituição pertencem aos incrementos posteriores.

### Como funciona a pendência entre duas Secretarias

No percurso intersecretarial, P1 é humano: um agente designado da Secretaria responsável solicita uma participação à fila institucional de outra Secretaria. O destino não recebe autorização para editar o FORM 1 e o Registro não troca de responsável institucional.

```mermaid
flowchart LR
    N["Planejamento<br/>mantém o Registro"] -- "P1: solicita participação" --> F["Fila institucional<br/>Finanças"]
    F -- "P2: agente designado assume" --> T["Providência em atendimento"]
    T -- "P3: resposta + evidências" --> R["Resposta lacrada"]
    R -- "P4: origem aceita" --> E["Pendência encerrada"]
    E -. "Registro continua em Planejamento" .-> N
```

A resposta possui um contrato pequeno e fechado: etapa executada, entrada recebida, operações realizadas, saída produzida, interfaces com a etapa seguinte e referências de evidência. Campos inesperados ou evidência vazia são recusados. Na carga fictícia, `agente_pendencia` representa a designação prévia pela chefia mencionada no SAD; não é sinônimo de `responsavel_registro`, `preenchedor`, analista ou validador.

Enquanto a participação estiver ativa, a futura tela da unidade destinatária mostra a providência recebida ou atribuída e informa que a conclusão está bloqueada. Depois do P3, a unidade de origem vê a resposta aguardando decisão. O P4 encerra a pendência e libera o portão de conclusão. Duas pessoas tentando assumir ao mesmo tempo não produzem dois responsáveis: somente a primeira confirmação vence.

### O que acontece quando o agente responsável valida

O I5 só aceita o pedido da pessoa que aparece como responsável atual da análise. Quando ela valida, o sistema encerra a análise, marca o FORM 1 como **Validado** e aponta a versão examinada como a versão vigente. Na mesma operação, o G4 olha para as ações obrigatórias abertas e decide o estado global:

```mermaid
flowchart TD
    I5["I5<br/>Versão validada"] --> G4{"G4<br/>Há ação aberta?"}
    G4 -- "não" --> A["Registro<br/>Em andamento"]
    G4 -- "sim" --> E["Registro<br/>Em execução"]
```

Em linguagem simples: o agente responsável pela análise não escolhe manualmente entre **Em andamento** e **Em execução**. Ele apenas valida. Se existir uma providência que ainda precisa ser acompanhada, o sistema mantém o Registro em execução; se não existir, devolve-o a Em andamento, pronto para o G5 concluir formalmente o Registro.

### Como o Registro é concluído quando não há medidas

Validar e concluir são decisões diferentes. O I5 confirma o conteúdo técnico; depois, um agente com competência formal executa o G5 para encerrar institucionalmente o Registro:

```mermaid
flowchart TD
    V["FORM 1 Validado<br/>Registro Em andamento"] --> P{"Portões do G5"}
    P -- "FORM validado" --> A{"Há pendência aberta<br/>ou medida no ciclo?"}
    P -- "FORM incompleto" --> N["Conclusão recusada"]
    A -- "sim" --> N
    A -- "não" --> C{"Agente possui competência<br/>formal para concluir?"}
    C -- "não" --> N
    C -- "sim · G5" --> F["Registro Concluído<br/>Ciclo concluído"]
```

O G5 não é automático e não é consequência escondida do botão **Validar**. Ele exige o papel técnico provisório `concluidor`, encerra Registro e ciclo na mesma transação e preserva o FORM 1 e sua versão validada. Dois cliques simultâneos produzem uma única conclusão; se ocorrer uma falha, nada fica concluído pela metade.

### Como o Registro é concluído quando há medidas

A ação usada nesta etapa é propositalmente pequena: guarda estado, responsável, evidência e vínculos com o Registro, o ciclo e o Instrumento. Ela prova o percurso do M1a sem fingir que o FORM 4 completo já foi construído.

```mermaid
flowchart TD
    V["I5 valida o FORM 1"] --> G4{"G4<br/>Há ação aberta?"}
    G4 -- "sim" --> E["Registro Em execução"]
    E --> R{"Agente é o responsável<br/>pela ação?"}
    R -- "não" --> B["Finalização recusada"]
    R -- "sim" --> D{"Resultado da medida"}
    D -- "concluída" --> P["Evidência obrigatória"]
    D -- "encerrada" --> M["Motivo e evidência<br/>obrigatórios"]
    P --> G6{"Agente competente executa G6<br/>e todos os portões estão livres?"}
    M --> G6
    G6 -- "não" --> E
    G6 -- "sim" --> F["Registro Concluído<br/>Ciclo concluído"]
```

Em linguagem simples: validar o formulário não finge que a medida já foi cumprida. O responsável pela ação primeiro documenta o que aconteceu. Se a medida foi substituída ou deixou de ser aplicável, ele pode encerrá-la formalmente, mas precisa explicar o motivo e anexar evidência. Depois, outra decisão institucional acontece: um agente com o papel técnico provisório `concluidor` executa G6. O sistema confere FORM validado, ciclo ativo, pendências resolvidas e todas as ações finalizadas com evidência; só então conclui Registro e ciclo juntos.

O G6 também resiste a duplo clique e pedidos simultâneos. Se houver falha antes do commit, Registro e ciclo continuam Em execução, sem uma conclusão pela metade. A versão validada e a evidência da medida permanecem no histórico.

### Evolução visual planejada para a PoC ampliada

A PoC nuclear aceita permanece como referência funcional e visual estável. A evolução abaixo não altera retroativamente o M1a e não começa automaticamente: deverá constituir incremento próprio da PoC ampliada, depois de decisão expressa, com comparação antes/depois e testes proporcionais.

O objetivo é transformar a base visual já aplicada em um sistema pequeno de decisões reutilizáveis. Em vez de repetir valores em cada página, a interface poderá separar responsabilidades:

```text
app/estaticos/
├── tokens.css       cores, tipografia, espaços, raios e sombras
├── components.css   botões, campos, mensagens, tabelas e indicadores
├── motion.css       transições e preferência por movimento reduzido
└── estilo.css       composição específica das páginas
```

Um token é um nome estável para uma decisão visual. Se `--cor-acao` representar o azul institucional, a eventual alteração desse token poderá atualizar de modo coerente todos os botões, links e seleções que o utilizem. Isso reduz divergências e torna a revisão pela T.I. mais simples. O código vigente já utiliza variáveis CSS para a paleta básica; a divisão acima é uma evolução planejada, ainda não executada.

Antes de adotar biblioteca externa de componentes ou animações, a equipe deverá verificar benefício, acessibilidade, manutenção, segurança, compatibilidade com a identidade municipal e impacto nas dependências. A alternativa preferencial continua sendo HTML semântico e componentes CSS pequenos; uma biblioteca só será incorporada quando resolver problema demonstrável sem impor identidade estranha à Prefeitura.

O incremento poderá utilizar um painel curto de referências visuais aprovado pelo responsável do produto — por exemplo, Cartilha LGPD, páginas oficiais da Prefeitura, apresentação institucional e interfaces administrativas consideradas claras. As referências orientarão contraste, densidade, hierarquia, formas e sensação geral; não autorizam copiar marcas ou telas de terceiros e não substituem o manual oficial de identidade.

Movimento será funcional e discreto: confirmação de salvamento, expansão de seção ou mudança de etapa em aproximadamente 150 a 250 milissegundos. Não serão usados movimento contínuo, piscadas, parallax ou efeitos que atrasem o trabalho. A informação continuará disponível em texto e, quando pertinente, ícone; cor ou animação nunca será o único indicador. A preferência `prefers-reduced-motion` será respeitada.

Cada incremento visual deverá:

1. registrar objetivo, referência e decisão;
2. comparar a interface antes e depois em desktop e largura reduzida;
3. testar teclado, foco, contraste, mensagens, erros e estados vazios;
4. executar os testes HTTP afetados;
5. confirmar que nenhuma regra de domínio migrou para CSS ou JavaScript;
6. documentar limitações e dependências introduzidas.

As diretrizes resumidas estão em [`docs/contexto/design-system.md`](docs/contexto/design-system.md). Antes do primeiro incremento visual da PoC ampliada, a especificação completa deverá ser organizada em pasta documental própria e mantida no Git com as demais decisões do sistema.

## Marcos e critérios de saída

> 🗺️ **Para entender o percurso de um Registro no M1a em cinco minutos, veja o [Mapa do M1a](docs/arquitetura/MAPA_M1a.md)**: estados, percursos (sem medidas, com devolução, com medidas, pendência para outra Secretaria) e regras comuns. O mapa só ilustra; prevalecem o SAD 04 (REV12), o SAD 09 e a DA-39.

Cada marco tem as suas condições de entrada e de saída (SAD 09, seções 4A, 4C e 30). Cada critério de aceite (POC-CA) gera uma evidência de mesmo número (POC-EV): POC-CA-001 → POC-EV-001, e assim por diante. Uma camada só é aceita quando os seus cenários, testes e critérios forem verificados.

**Regras comuns a todos os marcos** (📘 SAD 09, seção 30):

- **Quem aprova:** o operador da PoC executa os testes; o **Encarregado de Dados** aceita o marco e eventuais exceções.
- **Como se encerra:** aceite registrado em ata da PoC, apresentada à T.I. junto com a transferência técnica e referenciada no SAD 10; evidências preservadas até o fim do Piloto. A minuta operacional está neste README e a versão preenchida deve indicar seu local de guarda.
- **O que impede:** nenhum defeito **crítico** (impede a finalidade do marco ou compromete integridade, segregação ou dados) ou **alto** (falha de requisito obrigatório sem contorno) pode estar aberto. O marco é reaberto se um desses defeitos aparecer depois do aceite.

*Na PoC nuclear, operador e aceitante são a mesma pessoa. Por isso as evidências são automatizadas e reproduzíveis: qualquer terceiro, inclusive a TI, pode reexecutá-las.*

| | M1a · PoC nuclear | M1b · PoC ampliada |
|---|---|---|
| Condições de entrada | SAD 09 aprovado e instrução "IMPLEMENTAR PoC" (seção 35); SAD09-02, 04, 06, 07, 08 e 09 resolvidas (DA-28, DA-34); SAD09-03 provisória | M1a aceito |
| Critérios de aceite | POC-CA-001 a 006, 009, 011, 014 e 015; cenários A1 a A4, A9 a A12, A14, A15, A28 a A30; testes POC-TS-001 a 009 | POC-CA-010, 012 e 013; cenários A5 a A7, A13, A16, A18, A19, A24, A31 a A33, A35, A36; testes POC-TS-010, 011, 013 a 017 |
| Evidências exigidas | POC-EV-001 a 006, 009, 011, 014 e 015 | POC-EV-010, 012 e 013 |
| Autoridade que aprova | Encarregado de Dados | Encarregado de Dados |
| Condição de encerramento | Critérios aprovados, cadeia de eventos verificada e ata do aceite | Critérios aprovados, cenários do M1a reexecutados e ata do aceite |
| Pendências que impedem avançar | Defeito crítico ou alto aberto; regra usada pelo código ainda sem registro no SAD 10 (hoje, nenhuma) | Defeito crítico ou alto aberto; G11 conforme DA-37 sem implementar; competência para cancelar Registro Concluído (DA-37, item 4) em aberto |

| | M2 · PoC ampliada | M3A · PoC ampliada |
|---|---|---|
| Condições de entrada | M1b aceito; contrato integral do FORM 1 aprovado (SAD09-05) e envelope de ingestão definido (SAD09-01) | M2 aceito; decisão SAD09-10 definida antes do encerramento da PoC |
| Critérios de aceite | POC-CA-007 e 008; cenários A17 e A34; teste POC-TS-012 | POC-CA-012, 016 e 017, com verificação final de todos os demais; reexecução dos cenários anteriores com o FORM 1 real |
| Evidências exigidas | POC-EV-007 e 008 | POC-EV-012, 016 e 017, mais as evidências reexecutadas |
| Autoridade que aprova | Encarregado de Dados | Encarregado de Dados |
| Condição de encerramento | Critérios aprovados e ata do aceite | Critérios aprovados, ata do aceite e Relatório de Encerramento e Transferência Técnica (SAD 09, seção 37): encerra a PoC |
| Pendências que impedem avançar | SAD09-01 ou SAD09-05 em aberto; cópias fictícias equivalentes aos formulários reais não preparadas | SAD09-10 em aberto; relatório não elaborado. O Piloto exige autorização própria (SAD 09, 4A.7) |

## Pacotes de implementação do M1b

O workflow é **um só**, definido no SAD 04. O escopo, os marcos e os testes de aceite estão no SAD 09. Os pacotes abaixo só **organizam o trabalho** dentro do M1b: não redefinem regras. A situação de cada pacote é *pendente*, *em execução* ou *concluído* (com testes). O **aceite formal**, com ata, é do M1b inteiro (SAD 09, seção 30).

```
M1a — PoC nuclear
M1b — Fluxos de controle
  M1b.1 — Autorizações, suspensão, retomada e cancelamento
          (inclui o P10 mínimo necessário ao cancelamento em cascata)
  M1b.2 — Reabertura e novos ciclos
  M1b.3 — Pendências completas, participação e continuidade
          (inclui P5 a P9 e a integração completa do P10; AB-02 decidida antes do aceite final)
  M1b.4 — Backup, restauração, integridade e adaptadores
```

| Pacote | Escopo principal | Cenários (SAD 04) | Testes | Critérios específicos | Situação |
|---|---|---|---|---|---|
| M1b.1 | Matriz provisória de autorizações; suspensão; retomada; cancelamento; P10 mínimo para o efeito em cascata | A5, A6, A35 | POC-TS-011, 016, 017 | Cenários aprovados | Pendente |
| M1b.2 | Reabertura; novo ciclo; preservação dos ciclos; ações e pendências pós-conclusão | A7, A13, A32, A33 | — | Cenários aprovados | Pendente |
| M1b.3 | P5 a P9; participação por unidade; continuidade institucional; reatribuições; integração do P10 ao fluxo completo | A16, A18, A19, A24, A31, A36 | — | POC-CA-010 | Pendente |
| M1b.4 | Backup; restauração; evidências; verificação das cadeias; adaptadores simulados | — | POC-TS-010, 013, 014, 015 | POC-CA-012 e 013 | Pendente |

*Fora do M1b:* A17, A34, POC-TS-012 e POC-CA-007 e 008 pertencem ao **M2** (ingestão, mapeamento e reprocessamento). Cada cenário, teste e critério do M1b aparece em exatamente um pacote.

**Dependências explícitas** (o pacote só começa quando estiverem cumpridas):

| Pacote | Dependências |
|---|---|
| M1b.1 | M1a aceito; matriz provisória de autorizações; **regras de prazo decididas** (O-84); calendário da PoC definido; P10 mínimo para o cancelamento em cascata |
| M1b.2 | M1a aceito; **percurso com medidas e G6 comprovados no M1a**, com a ação obrigatória sintética disponível (usada no A32); regras de ciclo e de preservação das ações definidas |
| M1b.3 | M1b.1 concluído; P1 a P4 disponíveis; regras de substituição e reatribuição definidas; **AB-02 decidida antes do aceite final** (não impede o início do pacote; se não virar situação autônoma, registra-se qual dos quatro casos absorve o comportamento) |
| M1b.4 | Pacotes funcionais anteriores concluídos; conteúdo do backup definido; ambiente limpo de restauração; contrato dos adaptadores e verificação das cadeias disponíveis |

**Critérios gerais**, reaplicados como verificação em cada pacote: POC-CA-001 (requisitos obrigatórios implementados), 002 (todos com método de verificação), 003 (cenários críticos executados), 014 (ausência de dados reais) e 015 (nenhum defeito crítico ou alto aberto).

## Próximos passos

| Ordem | Passo | O que inclui | Marco |
|---|---|---|---|
| 1 | Etapa 2d: testes automatizados | Converter os cenários atuais em testes (pytest), num banco de teste próprio | M1a |
| 2 | Etapa 2d: correções | Idempotência estrita, tratamento específico das recusas do banco, papéis explícitos no pedido, numeração anual (D4), um contexto por Registro (D1) | M1a |
| 3 | Etapa 2d: advertência e transversalidade | Resolução da advertência de família e declaração de transversalidade (D2) | M1a |
| 4 | Concluir o núcleo do workflow | Rascunho, versão, submissão (com a verificação material), retirada da submissão antes da análise (I4, cenário A11), análise com segregação e reatribuição da análise (I14, cenário A14), devolução com pendência (P1 a P4, e P5/P6 no percurso da devolução), validação, conclusão e pendência intersecretarial; ação obrigatória sintética mínima e percurso com medidas (I5 → G4 → Em execução → G6) | M1a |
| 5 | Formalizar os testes de aceite do M1a | Os nove testes possuem cobertura técnica relevante; consolidar a rodada identificada, associar o POC-TS-009 ao commit do checkpoint e gerar as evidências POC-EV conforme a [matriz de aceite](docs/aceite/MATRIZ_ACEITE_M1A.md) | M1a |
| 6 | Fechar as decisões normativas pendentes | Competência do item 4 da DA-37 (quadro abaixo) | M1a → M1b |
| 7 | Executar o M1b em quatro pacotes | M1b.1 a M1b.4, cada um só depois de cumpridas as suas dependências (quadro "Pacotes de implementação do M1b") | M1b |

## Pendências normativas consolidadas

| Item | Assunto | Natureza | Quem decide | O que bloqueia | Onde será registrado |
|---|---|---|---|---|---|
| O-80 | Curadoria e carga dos catálogos | ⏳ Responsável institucional e conteúdo inicial pendentes; método operacional definido | A definir | Catálogo definitivo (na PoC, objetos e contextos são fictícios) | SAD correspondente (SAD 05 e SAD 03) |
| O-82 | Consolidação documental da decisão do G11 no SAD 04 | 📄 Consolidação (decidido na DA-37) | Encarregado | Nada na PoC | SAD 04, na revisão pós-PoC |
| O-83 | Consolidação documental de contextos, bases e famílias | 📄 Consolidação (decidido na DA-38) | Encarregado | Nada na PoC | SADs 02, 04, 05, 08 e 09, na revisão pós-PoC |
| D1, D2, D4 e devolução | Um contexto por Registro; advertência e transversalidade; numeração anual; devolução com congelamento por hash e P5/P6 | 📄 Consolidação (decidido na DA-39, SAD 10 REV16) | Encarregado | Nada na PoC | SADs 02, 03, 05 e 08, na revisão pós-PoC |
| DA-37, item 4 | Papel competente para cancelar Registro Concluído | ⏳ Decisão pendente | Encarregado | Cancelamento de Registro Concluído (M1b) | SAD 03 |
| AB-02 | Saída não programada como quinta situação de continuidade | ⏳ Decisão pendente | Encarregado | Aceite final do M1b.3 (não impede o início) | SAD 04 e SAD 02 |
| Prazos (O-84) | Regras de prazo na suspensão: contagem por tipo de prazo, retomada, prazos pausáveis, alteração da data, histórico, calendário | ⏳ Decisão de entrada do M1b.1 (proposta registrada no O-84) | Encarregado | Início do M1b.1 | SAD 04 (14) e SAD 10 |
| SAD09-01, 05 e 10 | Envelope de ingestão, contrato integral do FORM 1, decisão de encerramento | ⏳ Decisão pendente | Conforme SAD 09, seção 33 | Entrada do M2 e encerramento do M3A | SAD 09 e SAD 10 |
| Temporalidade e descarte | Referência oficial, versão, marco inicial, prazo, destinação, suspensão e evidência da execução | ⏳ Articulação institucional | Grupo municipal responsável pela temporalidade, com participação da governança LGPD | Automação de alertas e descarte na PoC ampliada; não bloqueia a PoC nuclear fictícia | FORM 1 integral, SADs afetados e tabela oficial de temporalidade |

## Tecnologias (DA-28)

Python 3.14 · PostgreSQL 18 · SQLAlchemy · psycopg · python-dotenv · pytest · FastAPI · Jinja2

## Refinamento posterior ao aceite do M1a — papéis de abertura e preenchimento

O aceite técnico e institucional registrado em 22/10/2026 permanece associado à rodada `M1A-20261022-001`, ao checkpoint `df2db0f5b49579844eacd6107a633da14176f427` e aos 189 testes então executados. O refinamento posterior não reescreve essa evidência histórica nem constitui um novo aceite institucional.

Em 24/10/2026, a PoC nuclear foi ajustada para explicitar dois papéis que podem ser acumulados pela mesma pessoa:

- o **Agente Público Autorizado responsável pelo Registro**, ponto focal LGPD da Secretaria, abre e coordena o Registro;
- o **servidor preenchedor** registra e complementa as informações do FORM 1, sempre com autoria individual.

O Agente pode possuir as duas autorizações e abrir e preencher o mesmo Registro. Outros servidores autorizados podem possuir somente a autorização de preenchimento e colaborar sob a coordenação do Agente. O Registro continua pertencendo à Secretaria responsável, e a segregação entre quem submete/preenche e quem analisa ou valida na T.I. continua obrigatória.

A massa exclusivamente fictícia demonstra esses percursos. A suíte completa posterior ao ajuste aprovou **193 de 193 testes** no banco `lgpd_poc_teste`. Esse resultado é evidência técnica do refinamento; sua incorporação a uma nova rodada formal ou ata, se necessária, continua sendo um ato institucional.

O resultado reproduzível dessa execução está no [Adendo da rodada complementar `M1A-20261024-002`](docs/aceite/ADENDO_RODADA_COMPLEMENTAR_M1A_2026-10-24.md). O adendo não modifica a ata já documentada nem substitui a rodada formal anterior.

## Instalação e execução

O passo a passo para montar o ambiente (Python, PostgreSQL, `.env`) e rodar a PoC — instalação, migrações, carga fictícia, demonstrações e testes automatizados — está em **[docs/operacao/INSTALACAO.md](docs/operacao/INSTALACAO.md)**.

Resumo, numa base já configurada:
```
python -m instalacao.criar_tabelas
python -m carga_ficticia
python -m pytest
python -m uvicorn app.main:app --reload
```

Com o último comando em execução, a tela fica disponível em `http://127.0.0.1:8000`. Ela usa somente as pessoas, contas e Registros fictícios da PoC.

## Guia do repositório para a T.I.

Ao acessar o GitHub, a T.I. encontrará a PoC executável e a documentação necessária para compreender, instalar, testar e revisar este recorte. O ponto de entrada é este `README.md`.

```text
governanca-lgpd-hortolandia/
├── README.md                 visão funcional, situação e instruções principais
├── AGENTS.md                 guardrails para agentes de IA
├── .env.exemplo              variáveis locais sem senhas reais
├── requirements.txt          dependências Python
├── pytest.ini                configuração dos testes
├── app/                      domínio, workflow, banco e interface web
├── carga_ficticia/           pessoas, unidades e catálogos exclusivamente fictícios
├── demonstracoes/            percursos reproduzíveis da PoC
├── instalacao/               criação das estruturas iniciais
├── migracoes/                evolução controlada do banco de dados
├── scripts/                  verificações e ensaios técnicos auxiliares
├── testes/                   testes automatizados e cenários de regressão
└── docs/
    ├── aceite/               matriz, relatórios e evidências consolidadas
    ├── apresentacao/         material de passagem e seu gerador editável
    ├── arquitetura/          contratos e mapas técnicos da PoC
    ├── contexto/             resumos para leitura inicial por agentes de IA
    ├── design-system/        identidade visual e evolução futura da interface
    ├── diario/               histórico cronológico das decisões e execuções
    ├── operacao/             instalação, execução e procedimentos operacionais
    ├── planejamento/         marcos, backlog e organização dos incrementos
    └── revisoes/             revisões técnicas realizadas durante a construção
```

### Roteiro de leitura recomendado para a T.I.

| Ordem | Local | O que a equipe encontrará |
|---|---|---|
| 1 | `README.md` | Escopo, regras do domínio, estado do M1a, limitações e comandos principais |
| 2 | `docs/operacao/` | Passo a passo para preparar o ambiente e executar a PoC |
| 3 | `docs/arquitetura/` | Contratos técnicos e mapas que ligam a interface ao workflow |
| 4 | `docs/aceite/` | Cenários formais, rodadas identificadas e resultados dos testes |
| 5 | `app/` e `testes/` | Implementação das regras e provas automatizadas de seu comportamento |
| 6 | `docs/diario/` | Decisões, limitações e mudanças registradas ao longo do trabalho |

Os SADs numerados e a Cartilha LGPD continuam como fontes oficiais no pacote institucional `Solution_Architecture_Document_(SAD)_Documento_de_Arquitetura_da_Solução`. O GitHub contém a implementação da PoC, seus contratos de apoio e os materiais de apresentação; não substitui a coleção oficial dos SADs nem a Cartilha.

## Documentos deste repositório

| Documento | Para que serve |
|---|---|
| [Contrato de identidade e contexto inicial](docs/arquitetura/CONTRATO_IDENTIDADE_E_CONTEXTO_INICIAL.md) | Registra matrícula, autenticação futura e o percurso Secretaria responsável → serviço/processo/atividade → contexto → G1 |
| [docs/arquitetura/MAPA_M1a.md](docs/arquitetura/MAPA_M1a.md) | O percurso de um Registro no M1a, em diagramas (ilustrativo; prevalecem os SADs) |
| [docs/aceite/MATRIZ_ACEITE_M1A.md](docs/aceite/MATRIZ_ACEITE_M1A.md) | O que cada POC-TS-001 a 009 comprova, a cobertura já existente e as evidências que ainda faltam para o aceite |
| [docs/aceite/RELATORIO_TECNICO_POC_TS_009.md](docs/aceite/RELATORIO_TECNICO_POC_TS_009.md) | Resultado sintético do ensaio de volume com 1.000 Registros, 50.000 eventos e reconstrução de amostra |
| [docs/aceite/ADENDO_RODADA_COMPLEMENTAR_M1A_2026-10-24.md](docs/aceite/ADENDO_RODADA_COMPLEMENTAR_M1A_2026-10-24.md) | Registra os 193 testes executados após separar abertura e preenchimento, sem alterar a ata existente |
| [docs/arquitetura/ARQUITETURA_POC.md](docs/arquitetura/ARQUITETURA_POC.md) | Camadas do sistema, responsabilidades e mapa das pastas |
| [docs/operacao/INSTALACAO.md](docs/operacao/INSTALACAO.md) | Montar o ambiente e rodar a PoC |
| [docs/diario/DIARIO_POC.md](docs/diario/DIARIO_POC.md) | Registro datado de tudo o que foi feito |
| [Apresentação à T.I. — versão 11](docs/apresentacao/Apresentacao_TI_Sistema_LGPD_M1a_v11.pptx) | Expõe a jornada, os FORMs, os SADs, o fluxo de papéis e a árvore do repositório disponível à T.I. |
| [docs/revisoes/](docs/revisoes/) | Revisões técnicas de etapas (ex.: Etapa 2c) |

**Organização das pastas:** pasta na raiz = código (`app`, `instalacao`, `migracoes`, `carga_ficticia`, `demonstracoes`, `scripts`, `testes`); `docs/` = texto.

## Autoria

Elaboração: **Ailton Vendramini** — Encarregado de Dados da Prefeitura Municipal de Hortolândia (Decreto Municipal nº 5.200/2023).

## FORM 2 REV21.2 na demonstração local

A preparação do AAL abre os 14 blocos pela régua numerada. O rascunho REV21.2 usa 255 identificadores do Mestre, conserva a origem vinculada e permite salvar blocos parciais. Salvar atualiza as perguntas dependentes. O caderno REV20 fica disponível para consulta na preparação. Os itens sujeitos à D11 admitem comentário para conferência. O catálogo REV21.2 fica em app/catalogos, fora da área estática.


### Conferência demonstrativa da consolidação do FORM 2 — 11/11/2026

Na fila do AAL, abrir uma participação assumida e selecionar **Conferir consolidação**
(também acessível pelo Bloco 14). A página reúne pendências, complementações,
manifestações e indicações para os FORMs 3 e 4. **Registrar conferência demonstrativa**
preserva uma versão da síntese e das fontes, com autoria e histórico. Mudanças nas
fontes exigem nova conferência. O registro não encerra o FORM 2 nem substitui D11;
obrigatoriedade e classificação impeditiva ainda dependem de deliberação.

As visitas na navegação são indicadas somente nos blocos abertos nesta sessão,
e os cartões têm altura uniforme. O resumo não exige migração adicional.
Detalhes: [contrato das filas](docs/arquitetura/FILAS_FORM2_REV22.md).


### Identificação visual das perguntas — 11/11/2026

As telas do FORM 1 apresentam prefixos como F1-1.2 no preenchimento, consulta, conferência e pendências, inclusive na origem consultada pelo FORM 2. A busca aceita F1-2.4 e 2.4. O formato é centralizado na macro de apresentação; chaves internas, campos enviados, âncoras e respostas existentes permanecem preservados. A numeração dos blocos não mudou. Documentos históricos publicados não foram reescritos.

### Confirmação de salvamento do FORM 2 — 11/11/2026
Após salvar um bloco, a própria tela confirma o salvamento. No Bloco 1, se a complementação estiver aberta, informa também: ‘Complementação solicitada à origem.’ O aviso é conferido contra o comando persistido, responsável, participação, bloco e versão. Não exige abrir a consolidação. Sete testes de filas passaram; inspeção visual desta alteração ainda não realizada.


### Incremento demonstrativo REV22 — 11/11/2026

Implementado por autorização do responsável pelo projeto nesta conversa: edição candidata do FORM 1 e respostas candidatas do FORM 2. Esta entrada atualiza o estado demonstrativo descrito anteriormente, sem modificar homologações históricas.

- FORM 1: catálogo privado de 145 identificadores; adoção explícita pelo ARP atual, snapshot anterior preservado, equivalência WPP, retirada sem apagamento da 9.2.1 e arquivamento de respostas incompatíveis. Cinco campos novos começam vazios. Conjuntos dos blocos 3 e 10 possuem identidade própria. A edição antiga não pode sobrescrever rascunho adotado.
- Acesso: no Registro, usar “Abrir edição candidata REV22 do FORM 1”. Depois de adotado, o Registro direciona à nova edição. A versão já vinculada ao FORM 2 não é substituída automaticamente. O fluxo de apresentação e confirmação interna pelo APA continua separado da homologação.
- FORM 2: os 12 controles antes informativos do Bloco 2 recebem respostas; itens D11 aceitam respostas candidatas somente no percurso demonstrativo por filas. O resultado em F2-14.1 pode aparecer na consolidação como não homologado. A API antiga conserva a restrição D11.
- Integração: origem REV22 inclui respostas dos conjuntos; faixa etária ausente em origem antiga é indicada como informação não disponível, sem inferência. Consulta F2-13.9 utiliza a resposta candidata de F2-5.7.
- Evidência: 73 testes passaram, sem falha, erro ou salto; após ajustes finais de apresentação e entrada inválida, os cinco testes do incremento passaram novamente. Suítes: test_rev22_candidata, test_rev18_form1, test_leitura_preenchimento_form1, test_etapa1_form1_integral, test_respostas_form2_etapa1, test_form2_rev212, test_http_form2_rev212, test_filas_form2_rev22 e test_consolidacao_form2. Execução exclusiva em lgpd_poc_teste.
- Referência de código: HEAD 6829688c4349e8ea419cda7343d104fb18c1e845 mais alterações locais não commitadas. Os testes se referem à árvore local, não somente ao HEAD. Catálogo privado e cadernos não foram publicados.
- Conferência visual: Bloco 2 inspecionado no navegador lateral; inspeção visual integral dos 14 blocos da nova edição do FORM 1 NÃO VERIFICADA. Rotas dos 14 blocos e percurso até origem do FORM 2 verificados por testes.
- Limites: obrigatoriedade e encerramento institucional continuam pendentes; pré-validação REV22 é consultiva. A cobertura não é uma homologação semântica exaustiva de todas as condições. Não houve envio de e-mail, implantação dos FORMs 3/4, alteração de credenciais ou migração automática dos registros existentes.

### Auditoria dos cadernos v3 — 11/11/2026

Executada a bateria integral: 821 testes nomeados (819 passaram, uma falha e um ignorado), mais 254 subtestes aprovados. O XML contabiliza 1.075 verificações ao incluir os subtestes. A falha em test_snapshot_form1_integral era a preparação da base anterior à migração: as tabelas REV22 dependentes do snapshot não eram removidas antes dele. O teste foi corrigido com remoção e recriação explícitas dos dependentes, exclusivamente na base de testes, mantendo as verificações de imutabilidade e recusa de reversão com snapshots.

A rodada complementar abrangeu test_snapshot_form1_integral, test_catalogo_form2_rev18, test_filas_form2_rev22 e test_consolidacao_form2, com o Mestre REV18 correto configurado. Todos passaram. Os resultados da rodada integral e da complementar permanecem separados no manifesto privado v3; não se declara nova rodada integral após corrigir o teste. Nenhum código de aplicação foi alterado nesta correção.

O manifesto inclui hashes de migracoes/, .gitignore, estados anteriores e posteriores à correção e cada resultado de teste. Os três catálogos privados foram conferidos por git check-ignore e git ls-files: ignorados e não versionados. A comparação privada dos 255 itens confirma os enunciados e instruções; há uma diferença de rótulo em F2-9.7.2 (ausência de “especificar” no sistema), registrada para correção editorial. Advertências da rodada: depreciação de alias AnyIO e identificador de operação OpenAPI duplicado em rota legada; não foram tratadas como testes aprovados nem corrigidas neste incremento.



### Estabilização e execução integral única — 11/11/2026

Após os ajustes, uma única bateria integral concluiu com **844 testes nomeados e 254 subtestes aprovados**, sem falhas, erros ou testes ignorados (1.098 verificações no XML; 777,691 segundos). O Mestre REV18 foi informado explicitamente por MESTRE_REV18_DOCX. Este resultado substitui o uso de cobertura reconciliada como evidência corrente; não soma a rodada anterior com a complementar. HEAD: 6829688c4349e8ea419cda7343d104fb18c1e845 mais alterações locais. Os hashes dos 257 arquivos registrados, inclusive migracoes/, permaneceram iguais durante a execução.

Foram acrescentados 23 casos nomeados em test_estabilizacao_form2.py e test_reversao_segura_form2.py: persistência e reabertura dos 12 campos do Bloco 2 pela rota HTTP; respostas D11 não homologadas; F2-14.1 sem encerramento; F2-1.3.1 por divergência mesmo com origem suficiente; complemento de F2-9.7.2; rótulos estáveis; recusa de reversão com dados/dependentes e reversão transacional da infraestrutura vazia. Reversão não foi executada na base demonstrativa.

Os 176 rótulos operacionais “A CONFIRMAR” foram corrigidos para “A confirmar”, preservando códigos, condições e demais campos; a mensagem de exclusividade acompanha a grafia. F2-9.7.2 exibe “Outra hipótese do art. 33 (especificar)” e conserva o complemento salvo. A alteração dos rótulos do catálogo privado foi documentada com hashes anterior/posterior e checksum atualizado, sem reescrever documentos históricos.

Os quatro catálogos privados continuam ignorados e não versionados. Manifesto, lista nominal, log e XML neutro encontram-se em work/estabilizacao do workspace de elaboração, para uso interno. Nenhum push, envio SMTP ou nova rodada de PDFs. Permanecem os avisos de depreciação AnyIO e operação OpenAPI duplicada, registrados sem ocultação. A inspeção visual integral do FORM 1 REV22 e a documentação do percurso APA/ARP estão pendentes; sua adoção permanece fora da apresentação. Aprovação automatizada não equivale à D11 ou ao aceite institucional.


### Pacote público de continuidade — 11/11/2026

O repositório publica a implementação demonstrativa, os testes e a documentação técnica. Catálogos privados, Documentos-Mestres, cadernos e matrizes integrais de correspondência permanecem na instalação autorizada e não acompanham o clone. Os diretórios locais output/, outputs/ e work/ também não são publicados. A edição candidata não constitui entrega institucional concluída.

A bateria integral de 844 testes e 254 subtestes foi executada na instalação autorizada, com os insumos privados. Para reproduzi-la é necessário obter os catálogos por canal autorizado, a matriz documental em docs/planejamento/GOV_FORMS_REV18_02/correspondencia_v1.csv e configurar MESTRE_REV18_DOCX. Esses dados não devem ser adicionados ao Git para fazer os testes passarem. Um clone público sem esses insumos não reproduz integralmente a bateria documental e das edições candidatas. Os testes públicos usam dados fictícios; a verificação literal de um enunciado privado foi substituída pela comparação do seu SHA-256, preservando a exigência de igualdade sem reproduzir o texto.

A publicação não migra registros existentes, não envia e-mails e não habilita produção. Permanecem pendentes a revisão visual integral do FORM 1, o fechamento funcional/visual do FORM 2, a consolidação documental dos FORMs 3 e 4 e as decisões institucionais/D11. A configuração SMTP permanece externa ao código.

### Retomada de 12/11/2026

A conferência demonstrativa abriu os 14 blocos de cada um dos FORMs 1 e 2 em duas larguras. O campo de complemento da edição REV22 do FORM 1 foi ampliado; os nomes acessíveis das seleções e textos incluem F1. Foram aprovados 24 testes focalizados de adoção, filas e consolidação, exclusivamente na base de testes. Não se trata de nova bateria integral nem aceite de todas as ramificações.

O [percurso APA/ARP/AAL](docs/operacao/PERCURSO_REV22_APA_ARP_AAL.md) e a [especificação candidata das sete telas do dashboard](docs/planejamento/DASHBOARD_SETE_TELAS_CANDIDATA.md) estão documentados. Os cadernos privados dos FORMs 3/4 e da D11 foram revisados; não integram o clone público. FORMs 3/4 e dashboard continuam sem implementação nesta rodada; competências, homologação e SMTP permanecem pendentes. O [registro atualizado de pendências](docs/planejamento/BACKLOG_AJUSTES_POC_AMPLIADA.md#12112026--retomada-das-pendências-e-limites-da-entrega) distingue entregas e limites.

### Atualização coordenada dos documentos — 12/11/2026

Cartilha REV30.16 candidata, Mestre REV22.0 candidata v6 e palestra v16.8 candidata passam a compartilhar a mesma orientação sobre papéis, filas, ciência do DPO, risco residual, verificação e prazos. As versões anteriores e os controles históricos foram preservados. O [registro técnico de governança candidata](docs/planejamento/GOVERNANCA_RISCOS_ACOES_CANDIDATA.md) distingue propostas, estado demonstrativo e decisões pendentes.

O Mestre reúne 145 itens do FORM 1, 255 do FORM 2, 77 propostos do FORM 3 e 39 propostos do FORM 4. As contagens dos FORMs 3/4 representam especificação, não implementação. Autoridades, delegações, escala e triagem, verificador, prazos e escalonamento dependem de deliberação; D11 permanece pendente. O DPO orienta e manifesta-se, sem receber automaticamente competência para aceitar risco ou aprovar prorrogação/cancelamento.

Esta atualização é documental: não migra respostas, não substitui a Cartilha servida pelas ajudas, não ativa SMTP e não implementa FORMs 3/4 ou dashboard. Os documentos integrais e seus catálogos continuam privados. A incorporação futura da Cartilha na aplicação exige mapa de vínculos versionado e testes dos destinos. Não foi executada nova bateria de aplicação nesta revisão.

### Fila do FORM 2 — ajuste de apresentação de 12/11/2026

Um cartão por Registro reúne as participações autorizadas e o acesso secundário “Ver pendências e respostas”. “Abrir FORM 2” é a ação principal. O encaminhamento da origem confirmada só aparece para APA em exercício; a autorização por Registro continua sendo verificada no servidor. Não altera respostas ou histórico.

Na tela de pendências, a linguagem visível usa “nova versão do FORM 1”. Os comandos ficam à direita, os identificadores técnicos no histórico e a decisão de versão só aparece quando há resposta aceita. A fila distingue destinatário não definido de espera de resposta. Inspeção visual deste ajuste: pendente de vistoria com o usuário.

As telas de participação, blocos e pendências identificam o servidor, a função assumida e a unidade. A indicação de edição depende de responsabilidade, autorização vigente e estado em atendimento; origem e participação ainda não assumida não são apresentadas como AAL em exercício.

O contrato de pendências e retorno está em `docs/arquitetura/CONTRATO_PENDENCIAS_FORM2_V9.md`. Na vistoria de 12/11/2026, foram separados responsável/prazo, vínculos e retirada; a chave interna de cada formulário foi ajustada ao limite de 64 caracteres. A inspeção visual com massa sintética em 1366 e 600 pixels verificou alinhamento dos comandos e ausência de rolagem horizontal. A bateria completa tem resultado próprio; isso não representa homologação D11.

Verificação de 12/11/2026: bateria completa com 1.118 aprovados, 2 expectativas de interface desatualizadas e 1 cotejo REV18 pulado. Após correções, rodada final dos módulos afetados: 61 aprovados, sem falhas. Não equivale a uma segunda execução integral nem à homologação institucional.

### Retorno da origem — navegação (12/11/2026)

A tela de pendências oferece à origem o botão **Complementar FORM 1**, à direita, para a edição REV22 do mesmo Registro e conta, com a régua existente dos 14 blocos. A orientação distingue complementar/apresentar ao APA/devolver da conferência e escolha de versão pelo AAL. A adoção da REV22, quando necessária, permanece explícita; o link não altera respostas, permissões ou versões históricas.

A preparação do rascunho usa linguagem orientada ao servidor: **Preparar o FORM 1 para complementação** e **Atualizar e continuar**. A revisão candidata fica em Detalhes da versão. Mantidos a confirmação obrigatória, o comando de adoção explícita e a preservação histórica (12/11/2026).

Na preparação e no Bloco 1, retirado o painel Detalhes da versão e incluído acesso contextual ao tópico Levantamento da realidade da Cartilha local conferida (REV30.13). Link em outra aba, somente quando a seção está disponível e o acesso é local. Não representa atualização da integração para edições posteriores da Cartilha.

FORM 1 REV22: salvamento fixo no rodapé, à direita, disponível somente durante edição autorizada. Botões associados aos formulários existentes; conjuntos dos blocos 3 e 10 têm comando separado. A apresentação ao APA aparece na mesma barra após salvar, conforme a sequência descrita abaixo.

Apresentação ao APA: botão azul exibido após salvamento bem-sucedido da versão corrente. Nova edição o oculta até salvar novamente. Indicador de navegação não concede autorização; validações de domínio permanecem vigentes.

Barra de ações do FORM 1: Salvar bloco precede Apresentar ao APA, que aparece na mesma barra após salvar e é ocultado por nova edição; em tela estreita, a ordem permanece vertical. Comandos continuam em formulários separados.

Padrão global de cursor: mãozinha em ações habilitadas, indisponível em controles desabilitados e espera durante processamento sinalizado. Campos de texto preservam o cursor de edição.

Durante a espera pela conferência, o botão Consultar conferência interna no FORM 1 REV22 aparece somente ao APA em exercício da unidade do Registro. A origem mantém o aviso de espera; autorização do destino permanece inalterada.

Retorno da origem (12/11/2026): a seleção da apresentação confirmada identifica autor, data da apresentação e data de confirmação pelo APA; o número interno continua preservado. A ação foi denominada Enviar resposta ao solicitante. Envio, aceite e adoção da nova fonte continuam atos distintos.

Conferência da resposta pelo AAL: antes da justificativa e das ações de aceite ou novo complemento, a tela apresenta o texto enviado pela origem e sua autoria. Uma consulta expansível permite ler o FORM 1 confirmado vinculado àquela resposta, incluindo itens sem resposta. A leitura usa a apresentação histórica com verificação de integridade, não o rascunho atual. O acesso integral permanece restrito ao AAL principal autorizado; não amplia o escopo das participações temáticas. Respostas legadas sem texto de envio identificável recebem aviso explícito, sem reconstrução inventada.

Verificação focal de 12/11/2026: 50 testes passaram nos módulos test_rev22_candidata, test_governanca_form2_v9, test_confirmacao_conferencia_form1_integral_8ag e test_conferencia_interna_form1_integral_8ac. Evidência: evidencias/retorno_vistoria_2026_11_12.xml. O teste de adoção foi ampliado e reexecutado com sucesso para conferir ordem e unicidade dos botões, apresentação oculta antes de salvar e acesso à conferência exclusivo do APA (evidencias/barra_apa_vistoria_2026_11_12.xml). Banco isolado de testes, com dados fictícios. Esta bateria é parcial, não substitui a suíte completa nem a vistoria visual; os novos rótulos ainda aguardam conferência visual no navegador. O processo demonstrativo do usuário não foi enviado ou decidido por esta verificação.


### Verificação antes da publicação — 12/11/2026

Executada a bateria integral na base isolada de testes: 1.125 verificações no XML, sendo 1.119 aprovadas, cinco falhas e um cotejo documental ignorado por ausência da configuração do Mestre REV18. As falhas identificaram uma expectativa antiga do diálogo e quatro consultas históricas sem a identificação da estrutura. A identificação, o número interno e o lacre foram restaurados em uma seção recolhida de histórico, preservando autor e data nas decisões do APA.

Após a correção, os seis módulos envolvidos foram reexecutados integralmente: `test_clareza_conferencia`, `test_extensao_guarda_form1`, `test_extensao_medidas_form1`, `test_rev18_form1`, `test_confirmacao_conferencia_form1_integral_8ag` e `test_conferencia_interna_form1_integral_8ac`. Resultado: 77 testes aprovados, sem falhas, erros ou testes ignorados. A evidência está no XML local `evidencias/pre_push_correcao_2026_11_12.xml`; a rodada inicial está em `evidencias/pre_push_2026_11_12.xml`. Esta repetição focal não é uma segunda bateria integral. As evidências e os catálogos privados permanecem fora do Git; os testes não modificaram a base demonstrativa nem enviaram e-mails. Permanecem os avisos de depreciação e de identificadores OpenAPI duplicados, além das pendências de homologação e aceite visual.


### Entrada do Registro — ajustes de usabilidade (13/11/2026)

A página do Registro apresenta a próxima providência e o papel do usuário logo após a identificação e a mensagem de retorno. A designação do ARP precede as informações do Registro, a situação do FORM 1 e os demais instrumentos. O nome completo do agente selecionado também aparece abaixo da lista. Os comandos principais permanecem à direita.

Antes do rascunho, aparece a orientação de que o ARP ainda não o iniciou. Iniciar FORM 1 conduz à edição atual; quando necessária, a preparação do rascunho continua explícita e preserva o histórico. O acesso direto autorizado à edição sem rascunho retorna à próxima providência do Registro, sem criar dados por uma consulta e sem mostrar a antiga resposta técnica. Os links de preenchimento e consulta não exibem a revisão interna.

A abertura explica Serviço, Processo e Atividade com exemplos e apresenta Serviço com cedilha. Ao trocar o item do catálogo, o contexto continua sendo limpo para escolha explícita; a orientação agora informa esse comportamento. A Secretaria continua limitada à autorização do agente. Não foram acrescentados agentes fictícios na Cultura.

O cartão do FORM 2 conduz à fila institucional e explica a assunção por agente autorizado. Na demonstração, a conta explícita no endereço continua determinando o perfil daquela aba: trocar o usuário na Central não muda abas antigas. A Central informa essa limitação. Não houve mudança nas permissões ou autenticação.

Verificação: seis módulos, 69 testes, dos quais 68 passaram na rodada inicial; um teste ainda esperava a antiga expressão de designação do AAL pelo APA. Atualizada somente essa expectativa e reexecutado o módulo completo da Central: 15 testes passaram. Evidências locais: `evidencias/entrada_registro_2026_11_13.xml` e `evidencias/entrada_registro_central_2026_11_13.xml`. Banco isolado de testes; nenhuma execução da suíte integral ou aceite visual no navegador é afirmado nesta rodada. A nova disposição aguarda a vistoria do usuário. Sem commit ou push, conforme solicitado.


### Conferência, devolução e encaminhamento — 14/11/2026

**Implementado (commit `fbac689`).** A justificativa da devolução aparece ao ARP no cartão do painel ("Justificativa do APA"), na próxima providência do Registro e no topo do FORM 1 ("Devolvido para ajustes pelo APA"). Na conferência, o APA vê quantos e quais blocos estão sem respostas na versão apresentada. Apresentar ao APA e devolver para ajustes passaram a pedir confirmação; a confirmação de apresentação informa os blocos sem respostas. Depois de confirmar, o APA retorna à página do Registro com mensagem de sucesso. "Ver detalhes do Registro" leva à página do Registro. A página do Registro oferece "Encaminhar ao FORM 2" ao APA em exercício quando o Registro ainda não ingressou na fila e informa "Este Registro já ingressou no FORM 2" quando já ingressou. No FORM 1 REV22, a régua mostra o nome de cada bloco, os conjuntos dos blocos 3 e 10 são explicados, o aviso de espera muda conforme o perfil, a frase sobre a versão encaminhada ao FORM 2 só aparece quando há encaminhamento e o histórico anterior à atualização só aparece quando existe. Na edição REV22, o cartão do ARP mostra blocos sem respostas e "Obrigatoriedade em definição", em lugar da contagem de obrigatórios. Na consulta histórica, a data da apresentação é legível e o lacre de integridade tem explicação.

**Verificado em tela, 14/11/2026,** com o Encarregado de Dados e dados fictícios (LGPD-2026-00005; ARP Servidor Épsilon, APA Servidor Alfa): apresentação, devolução com justificativa, leitura da justificativa pelo ARP, reapresentação, confirmação, retorno à página do Registro, contagem de blocos vazios na conferência e caixa de confirmação ao apresentar. A caixa de confirmação da devolução não foi revista depois da correção. "Ver detalhes do Registro", "Instrumentos deste Registro" e "Consultar histórico de apresentações deste Registro" levam aos destinos corretos; o histórico lista as quatro apresentações, com resultados e justificativas. O Registro ingressou na fila do FORM 2 pela confirmação da apresentação 2 (rascunho 7), às 11h21, e aguarda responsável.

**P13 e P17 — 14/11/2026.** Na primeira confirmação, o APA vê “Confirmar e encaminhar ao FORM 2”. Nas seguintes, vê “Confirmar nova versão do FORM 1”. O diálogo explica o efeito de cada ação. No LGPD-2026-00005, o histórico registrou às 13h08 (horário de Brasília) a atualização automática da referência do rascunho **7** (apresentação 2) para o **9** (apresentação 4). O Registro continua **aguardando responsável**, com o ingresso original das 11h21 e uma única ciência ao DPO. Repetir a operação preservou o registro único da atualização. Passaram os 49 testes selecionados de conferência do APA, fila e governança do FORM 2.

**Limites.** Atualização documental: não foi executada bateria de testes nesta revisão do README. As observações remanescentes da vistoria — entre elas, caixas de confirmação do navegador em lugar do modelo institucional, numeração dupla de apresentação e rascunho, reapresentação sem destaque das mudanças, nomes de blocos cortados na régua, rolagem do link de histórico, data técnica em "Decisão registrada por" e "Reatribuir" exibido para participação nunca atribuída — estão na lista P1 a P24, fora do Git. Não há aceite institucional nem homologação D11.


## Atualização documental de 17/11/2026

O [SAD 10 REV17](docs/arquitetura/sad/SAD_10_DECISOES_DE_ARQUITETURA_REV17.md) registra as decisões DA-40 a DA-51, os requisitos de transferência à TI e as propostas AB-11 e AB-12, ainda em deliberação. A minimização do Registro macro remete às DA-17 e DA-19, sem duplicação.

Lote 8 aprovado na vistoria de 17/11/2026 e integrado ao `main` (`17338bf`). Cartilha, palestra e lista de revisão do Mestre permanecem locais. A P17 já está descrita acima e seu teste de atualização antes da primeira assunção está aprovado; não havia marca pendente dessa implementação a retirar no README.


Ajustes documentais de 17/11/2026: AB-10 encerrada pela DA-46; não se presume substituição do DPO. DA-51 (P41) aprovada, com implementação no próximo lote: segregação do AAL e vedação de autoindicação pelo APA. AB-12: requisitos de habilitação do AAL em deliberação; a PoC não verifica esses requisitos. ADR 000 não alterado.


### Lote 9 — aprovado e integrado (18/11/2026)

`correcoes-lote9`, baseada no `main` `b3ff0f8`, reúne componentes compartilhados de confirmação, faixa de ato e identidade fictícia, segregação DA-51 e ajustes de preenchimento e consolidação do FORM 2. Não representa aceite institucional nem autorização de produção. A grade do FORM 1 não foi redesenhada.

A conferência usa a porta 8009 e uma nova cópia da cópia da 8008. O comando de abertura e os relatórios detalhados ficam no pacote local `entrega-lgpd-lote9`; catálogo, evidências com enunciados e credenciais não acompanham o repositório. A primeira abertura exige usuário do PostgreSQL autorizado a criar a cópia; a senha é solicitada localmente. Lote 9 aprovado por Ailton na vistoria de 18/11/2026 e integrado ao `main` (merge `a739fe4`, ajuste de teste `1d0ae9b`).


### Lote 10 — branch de conferência (18/11/2026)

`correcoes-lote10`, a partir de `1d0ae9b`, aplica a deliberação das 13 classificações de análise e seus atalhos, a orientação de minimização da F2-10.2.1 e fontes oficiais da ANPD nos blocos 6, 9 e 13. Códigos salvos e respostas históricas permanecem preservados. A consulta e a avaliação continuam dependendo de ato do AAL; nenhuma avaliação foi automatizada. D5 permanece como limite provisório da PoC, conforme SAD 10.

Conferência na porta 8010, com nova cópia a partir da cópia da 8009. A abertura e o relatório ficam no pacote local `entrega-lgpd-lote10`; a primeira criação pede a credencial do PostgreSQL somente no terminal. A 8009 é preservada. Branch publicada para vistoria, sem merge nem autorização de produção.


## Lote 12 — FORMs 3 e 4 demonstrativos

A branch `lote-12-forms34-telas` acrescenta ingresso explícito pelo AAL, origem congelada,
avaliação conjunta Secretaria/DPO, triagem de RIPD e providências com aprovação,
execução, verificação independente e aprendizagem. Competências e metodologia
permanecem propostas em deliberação (D11); não autorizam produção.

O modelo municipal publicável está em `docs/modelos/MODELO_MUNICIPAL_RIPD_PROPOSTA.md`.
O bloco 15 do FORM 3 oferece consulta por página interna, com controle de acesso e selo D11.
Os catálogos editoriais dos FORMs 3 e 4 continuam no pacote privado local, fora do Git.
A migração é explícita: testes somente em banco `_teste`; a única exceção demonstrativa
é a cópia nominalmente autorizada `lgpd_lote12_3be0186939a7`. Abrir páginas ou iniciar o
servidor não instala proteções nem altera o esquema.

O relatório local do lote distingue testes automatizados de vistoria humana.

A Central de Acesso oferece os botões dos FORMs 3 e 4 para a página compartilhada
Riscos e providências, preservando o servidor em sessão. A lista e os atos continuam
limitados pelas permissões do domínio; abrir a lista não cria risco nem ação.

Na Central, os quatro instrumentos compartilham a lista de até três itens autorizados,
com indicação do excedente e acesso à lista completa. Os botões ficam no rodapé
dos cartões; os FORMs 3 e 4 abrem riscos e ações, respectivamente. As consultas
reutilizam as permissões das páginas de destino, sem executar atos.

### Vistoria 12-D — leitura dos atos (19/11/2026)

Os FORMs 3 e 4 mostram os atos registrados e seus conteúdos, autor e horário; a grade distingue perguntas respondidas de confirmação do ato. A triagem já registrada permanece visível e não reaparece como formulário vazio. O histórico permite filtrar apenas atos ou incluir salvamentos. A exibição deriva dos eventos existentes, sem refazê-los.

Na reavaliação, a nota conjunta vigente e os atos dependentes permanecem até a nova confirmação conjunta. A proposta e eventual divergência são mostradas separadamente; o histórico anterior é preservado.


### Ajustes demonstrativos 12-E — 19/11/2026

Planos e decisões têm leitura antes da confirmação e histórico visível. O cargo responsável pelo plano não substitui a autoria pessoal da execução; a verificação permanece independente. O RIPD fica no processo da Secretaria e o sistema registra somente sua referência. Novas decisões críticas são registradas pelo Gabinete com documento formal, preservando os atos anteriores. Sem migração ou liberação para produção. A carga da nova conta na cópia em vistoria exige autorização específica de gravação.


### Lote 14 — Parte 1, em conferência

A Central mostra os dois percursos dos FORMs e separa providências pessoais de acompanhamento. A classificação compartilhada em `app/providencias.py` é usada pela Central, seus fluxos e listas e por Riscos e providências. Uma atuação disponível por opção não é automaticamente uma pendência. Manifestações solicitadas e ainda não registradas entram para o DPO, preservado seu caráter consultivo. As filas e contagens do dashboard permanecem independentes e inalteradas.

Os fluxos usam as mesmas listas autorizadas dos seus destinos; um item abre diretamente, vários abrem a lista filtrada. São exibidos os três itens mais antigos por data de criação/ingresso, com acesso à lista completa. Acompanhamento fica recolhido. Os links fixos abrem as páginas de apoio fornecidas, em leitura. O redirecionamento de primeiro acesso, aprendizados públicos e temas pertencem às próximas partes. Esta entrega não altera servidores de vistoria.

### Lote 14 — apresentação inicial

A primeira entrada de cada conta fictícia abre Como funciona. A marca é por conta e navegador (cookie com validade de um ano); limpar os cookies reapresenta a orientação. Não é autenticação nem ato institucional. Fluxograma e Como funciona permanecem acessíveis na Central.

### Lote 14 — consulta por escopo

O APA consulta o dashboard da própria Secretaria. Aprendizados autorizados têm consulta global, com busca e filtro livre de Secretaria, sem links para os casos de origem. Riscos e ações da própria unidade podem ser consultados sem conceder competência para atos. As contagens operacionais do dashboard permanecem calculadas pelas funções anteriores.

### Lote 14 — temas das providências

Catálogo preliminar fechado T01–T19, com tema principal e até dois complementares. O tema principal é exigido no envio do plano para aprovação; salvar temas parcialmente continua permitido. Aprendizados preservam a classificação da última versão autorizada. Pedidos de inclusão ficam em análise pelo DPO e não criam tema. Registros anteriores permanecem com Tema não informado. A migração é explícita, aditiva e restrita aos bancos de teste e à cópia nominal autorizada da 8015; não é executada ao iniciar o servidor.

Verificação de fechamento do Lote 14: bateria completa com 1.229 verificações (1.178 aprovadas, 50 falhas e 1 ignorada). Em 25/11/2026, 49 falhas foram reproduzidas no código anterior `ec9a703`; a outra expectativa foi alinhada à consulta da própria Secretaria, preservando a recusa a outra unidade. O relatório local da entrega separa a rodada completa dos retestes direcionados. Não representa homologação nem merge no `main`.


### Lote 15 — correções de entrada, Painel e FORM 1

Branch `lote-15-pente-fino`, baseada em `37483f5`, sem merge. Etapa atual compartilhada entre Painel e detalhes; Central com acesso ao dashboard; FORM 1 com contagem de perguntas ativas, condições imediatas e ajuda por tópico da Cartilha. A obrigatoriedade do FORM 1 segue pendente. Duplicação no mesmo contexto permanece bloqueada; outro contexto na mesma Secretaria exige justificativa. Catálogo editorial atualizado somente no pacote privado, sem mudança dos valores históricos. Vistoria prevista na 8016 com cópia exclusiva da 8015, sem migração; resultados de verificação no relatório local da entrega.

Verificação em 25/11/2026: bateria completa única com 1.235 testes (1.168 aprovados, 66 falhas e 1 ignorado). Das falhas, 49 correspondem à referência anterior; as 17 diferenças do lote foram tratadas e verificadas em retestes direcionados, incluindo os seis testes novos. Resultado consolidado por teste: 1.185 aprovados, 49 falhas antigas e 1 ignorado; não representa uma segunda execução completa. Preservadas a autoria da conferência e a decisão prévia de transversalidade ao registrar justificativa de contexto. Conferência visual pendente; a cópia da 8016 será criada por Ailton quando puder executar o comando local.


### Lote 15-B — Parte A (26/11/2026)

Correções em branch separada, sem ativação nas vistorias anteriores: validação de alternativas separada de texto livre; erros de edição apresentados no próprio bloco com a tentativa preservada; conflitos de versão mantêm a recusa de sobrescrita. A abertura técnica do FORM 1 não representa início do preenchimento pelo servidor. A contagem inclui o nome editável (C173), sem definir obrigatoriedade. A Cartilha permanece na edição local vigente, com acesso por tópico em todos os blocos, fallback para Levantamento da realidade e sem navegação de volta ao sistema. O brasão usa o mesmo recurso institucional. Instrumentos do Registro levam às próprias instâncias autorizadas.

Validação da Parte A: 25 testes direcionados aprovados após adequação da expectativa de texto/isolamento da Cartilha. Conferência visual e bateria completa pendentes da entrega final. C164 identificado como defeito anterior ao Lote 15. Nenhuma migração.


### Lote 15-B — Parte B

A apresentação incompleta continua permitida, inclusive com respostas a confirmar, após ao menos um salvamento pelo servidor. O domínio verifica essa condição e a confirmação lista os blocos vazios. A ação aparece no bloco 14 e nos Detalhes. A abertura de Registro continua exclusiva do APA. O cartão reduzido para quem não tem acesso contém somente identificação, contexto, etapa e contato do APA. Os conjuntos dos blocos 3/10 e o cabeçalho podem ser salvos juntos em um único comando atômico; o salvamento individual permanece dentro do conjunto.

Testes direcionados: 13 cenários novos da Parte A/B aprovados; 27 testes anteriores do ciclo de conferência executados, com 24 aprovados e as três falhas antigas de segregação já constantes da referência. Preparações de teste passaram a salvar antes de apresentar, preservando as verificações de idempotência, concorrência e rollback.


### Lote 15-B — Parte C

Textos de orientação e abertura simplificados; controles gráficos duplicados retirados das orientações, sem modificar o catálogo privado. Títulos da Cartilha sem numeração de seção. O quadro editorial acrescentado pelo sistema sobre o fluxo demonstrativo foi retirado; não fazia parte do documento original. A edição local da Cartilha não mudou. Sugestões de canais aparecem selecionadas ao escolher outro item, podem ser desmarcadas e não substituem a confirmação do servidor. O texto da opção de ausência de canais permanece aguardando deliberação.

Sete testes direcionados da Parte C e da integração da Cartilha aprovados. Bateria completa e conferência visual registradas no relatório local final.

Fechamento do Lote 15-B: execução completa única com 1.243 casos identificáveis (1.169 aprovados, 73 falhas e 1 ignorado). O resumo numérico do pytest informa 1.250, mas o XML e as marcas do log enumeram 1.243; a consolidação usa os casos nominais. A comparação nominal encontrou 48 falhas antigas e 25 diferenças novas. Foi restaurado o aviso intersecretarial que a simplificação do cartão ocultava antes do primeiro salvamento; os cenários foram alinhados aos textos, à apresentação após salvamento e ao cartão reduzido aprovados, preservando verificações de permissão, versão e auditoria. Após retestes direcionados, o resultado consolidado por teste é 1.194 aprovados, 48 falhas antigas e 1 ignorado, incluindo os 15 testes novos aprovados. Não representa uma segunda bateria completa. O teste antigo da Cartilha passou. Sem push, merge ou migração; a vistoria na 8017 depende de cópia exclusiva e pasta fixada na entrega.


### Lote 16 — A1 (em desenvolvimento, sem ativação)

A duração do plano começa na aprovação. A verificação com redução parcial exige nota residual conjunta e decisão posterior; Alto/Crítico exigem aceitação pela autoridade. A Secretaria pode optar por reavaliação ou nova providência, preservando a nota vigente e a aprovação do novo plano. Atos anteriores permanecem registrados, com aviso quando não têm decisão posterior. A integração com as condições de aceitação pertence ao A2.

A2 acrescenta condições estruturadas com uma providência por condição, referência conjunta do RIPD e solicitação jurídica explícita na aceitação Crítica. As condições em aberto impedem nova aprendizagem. Quatro testes direcionados aprovados; sem ativação na vistoria.

Lote 16/A5: lista de lacunas e verificações nos blocos 13 e 16, controles com implementação/evidência e encaminhamento por origem estável. Catálogo público somente com identificadores e rótulos próprios; três itens permanecem desativados aguardando revisão. Sem migração.


### Lote 16-B — A9 (sem ativação na vistoria)

Dashboard com filas separadas de origem, Secretaria e verificação, pendências
próprias do APA, condições de aceitação abertas e decisão posterior à ação.
Cobertura em tabela; aprendizados com abas de navegação e modos Cartões/Lista;
providências com origem, prazo e tempo de espera pela aprovação.
Na circulação, o salvamento do bloco 8 distingue ausência de resposta de etapa
ainda não alcançada, excluindo condicionais fechadas. O critério aprovado em
26/11/2026 aparece em “Sobre este número” e no SAD 10.
O filtro de todas as Secretarias dos aprendizados permanece disponível.
Sem migração, gravação na base de vistoria ou mudança na porta 8018.
Testes e corte da entrega registrados no relatório local.

Fechamento do A9: uma bateria completa (1.309 casos: 1.259 aprovados,
48 falhas antigas, uma falha nova e um ignorado). A dependência indevida da
classificação pessoal foi retirada das filas institucionais, preservando o teste
de isolamento. Retestes direcionados: 24 aprovados. Consolidado por caso:
1.260 aprovados, as mesmas 48 falhas antigas e um ignorado; 15 testes novos
aprovados. Não representa uma segunda bateria completa. Corte após A9;
A3 (com C163) e os itens seguintes do 16-B permanecem pendentes.


Lote 16-B (A3/C163): situação e próxima providência no topo dos blocos dos FORMs 3 e 4; manifestações concentradas nos blocos próprios; barra de salvamento compartilhada nos FORMs 2 a 4. Implementado na branch de trabalho, ainda sem aceite visual.

Fechamento parcial do 16-B (A3/C163 e A7, 26/11/2026): 1.316 testes na bateria única; 1.266 aprovados, 49 falhas e 1 ignorado. A diferença para a referência era uma expectativa textual retirada por decisão do A3. Após atualização dessa expectativa e complemento da autoria, 8 retestes passaram. Consolidado: 1.267 aprovados, as mesmas 48 falhas antigas e 1 ignorado; 7 testes novos aprovados. Ponto de corte após A7: A11.3–7, A4 restante, A6, A12 e Parte B continuam pendentes. A vistoria 8018 permanece na versão anterior.
