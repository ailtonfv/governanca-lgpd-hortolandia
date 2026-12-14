# ZeloDados — Sistema Municipal de Governança e Proteção de Dados

Prova de conceito da Prefeitura de Hortolândia, desenvolvida pela Secretaria de Planejamento Urbano e Gestão Estratégica. É uma proposta do Encarregado de Dados, para avaliação da T.I.

> **Regra dos dados deste repositório.** Aqui ficam só o código, os testes com dados sintéticos e a documentação pública. Nunca entram CPF, senhas, matrículas, nomes de munícipes, a planilha do Inventário de Dados, os catálogos privados, a Cartilha em Word e as revisões restritas da Cartilha, ou o Documento-Mestre. Esses materiais formam o **pacote restrito**, mantido fora do Git.

## Como o ZeloDados foi construído

```mermaid
flowchart LR
    A["Cartilha LGPD<br/>o que o servidor precisa saber"] --> B["SADs<br/>as decisões, registradas"]
    B --> C["README.md<br/>como o sistema funciona"]
    C --> D["PoC ampliada<br/>11 casos reais das Secretarias"]
```

### Por que nessa ordem
- **A regra vem antes do sistema.** A Cartilha define o que o servidor deve fazer. O sistema só conduz o servidor por esse caminho e cita a Cartilha por tópicos.
- **Cada decisão fica registrada.** Os SADs mostram o que se decidiu e por quê. Quem assumir o sistema não depende de quem o escreveu.
- **A documentação independe da tecnologia.** Com Cartilha, SADs e README, o sistema pode ser refeito em outra linguagem ou plataforma, se a T.I. preferir.
- **A prova é com casos reais.** A PoC foi testada com os 11 Registros enviados pelas Secretarias, não com exemplos inventados.
- **Ela serve como evidência.** Perante a ANPD, o caminho documentado mostra como o Município organizou a sua governança de dados.

## Cartilha LGPD

A [Cartilha LGPD REV30.28 (versão em aprovação)](docs/cartilha/LEIA-ME.md) está em `docs/cartilha/`. A REV30.26 segue no pacote entregue à T.I. e é a revisão consultada pelo sistema.

## Para que serve

A Prefeitura trata dados pessoais em serviços, processos e atividades de todas as Secretarias. A LGPD exige saber:
- o que é tratado e para quê;
- com que fundamento;
- que riscos existem;
- o que está sendo feito a respeito.

O sistema reúne esse trabalho num **Registro LGPD** para cada serviço, processo ou atividade. Cada Registro tem histórico preservado, e cada ato registra quem o praticou.

## Os quatro FORMs

| FORM | O que faz | Quem atua |
|---|---|---|
| 1. Levantamento | Descreve o tratamento: dados, sistemas, guarda, compartilhamento | A Secretaria (ARP preenche, APA confere) |
| 2. Validação | Confere a base legal e a legitimidade do tratamento | AAL, com consulta ao DPO |
| 3. Riscos | Avalia lacunas e riscos e propõe a nota de risco | Secretaria e DPO, em conjunto |
| 4. Providências e aprendizado | Define providências com prazo e evidência, e registra o que se aprendeu | Secretaria; verificação por outra Secretaria |

A regra central é **"ninguém valida o próprio trabalho"**. A aceitação do risco cabe ao Secretário até a faixa Alto e ao Prefeito na faixa Crítico.

## Situação em 13/12/2026

- O ZeloDados foi apresentado à T.I. em 09/12/2026, com os 11 Registros reais enviados pelas Secretarias.
- A T.I. vai testá-lo numa máquina virtual, a partir de janeiro de 2027.
- Até o fim de 2026 entram os "Pontos de atenção" no relatório do servidor e o aviso no painel e no topo do FORM 1.
- Os dados reais da demonstração ficam fora do Git. O repositório guarda código, testes com dados sintéticos e documentação.

## Branches

- A branch `main` é a referência publicada na página inicial do repositório.
- A branch `lote-20-carga-form1` registra a preparação para a avaliação da T.I. As branches `lote-16-pente-fino` a `lote-19-preparo-carga` registram etapas anteriores.

## Documentos de arquitetura

Em [docs/arquitetura/sad/](docs/arquitetura/sad/) estão os originais de outubro de 2026: o ADR 000, que ocupa o lugar do SAD 00, e os SADs 01–06 e 08–09. A [nota de atualização](docs/arquitetura/sad/NOTA_DE_ATUALIZACAO_2026-12.md) registra o que mudou depois e indica o [SAD 10 (REV17)](docs/arquitetura/sad/SAD_10_DECISOES_DE_ARQUITETURA_REV17.md) como referência das decisões posteriores. O SAD 07 (Relatórios e Dashboards) não está incluído.

## Como instalar e testar

- **Testes:** 1.435 testes, 1.430 aprovados, 3 falhas, 0 erros, 1 ignorado e 1 xfail em 14/12/2026, no commit `77fbc8c`. Subtestes aprovados: 12. As 3 falhas vinham de testes presos a um rótulo de tela alterado no Lote 20V; um deles revelou que, na conferência interna, o cartão indicava o ARP em vez do APA. O cartão foi corrigido e os testes passam (`3a222b0`). O cartão do FORM 1 confirmado passou a mostrar a data da confirmação, sem responsável (`f52e3a9`).

Ver [Instalação e execução](docs/operacao/INSTALACAO.md) e [Estratégia de testes](docs/contexto/testing.md).

A máquina virtual de testes da T.I. é instalada seguindo o `INSTALACAO_UBUNTU.md`, que acompanha o pacote entregue por meio institucional.

## Histórico

Os registros datados de cada lote, até 29/11/2026, estão em [docs/historico/README_HISTORICO_ATE_2026-11-29.md](docs/historico/README_HISTORICO_ATE_2026-11-29.md).

## Contato

Encarregado de Dados (DPO) da Prefeitura de Hortolândia: lgpd@hortolandia.sp.gov.br
