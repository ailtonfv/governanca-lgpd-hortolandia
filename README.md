# ZeloDados — Sistema Municipal de Governança e Proteção de Dados

Prova de conceito da Prefeitura de Hortolândia, desenvolvida pela Secretaria de Planejamento Urbano e Gestão Estratégica. É uma proposta do Encarregado de Dados, para avaliação da T.I.

> **Regra dos dados deste repositório.** Aqui ficam só o código, os testes com dados sintéticos e a documentação pública. Nunca entram CPF, senhas, matrículas, nomes de munícipes, a planilha do Inventário de Dados, os catálogos privados, a Cartilha em Word ou o Documento-Mestre. Esses materiais formam o **pacote restrito**, mantido fora do Git.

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

## Situação em 10/12/2026

- **Os quatro FORMs e o dashboard** funcionam em demonstração.
- **Pontos de atenção:** orientações no Registro sobre dados declarados e perguntas sem resposta no FORM 1.
  - Quadros por nível no Registro e na conferência do APA, e faixas no Painel e no FORM 1.
- **Cartilha LGPD REV30.26:** cada bloco abre o tópico correspondente da Cartilha. São 54 associações conferidas.
- **Testes:** [BATERIA: a preencher por Ailton]
  - Para reproduzir a bateria, são necessários os catálogos privados do pacote restrito, indicados pelas variáveis de ambiente descritas em [Instalação e execução](docs/operacao/INSTALACAO.md).
- **Base da demonstração:** 11 casos reais do Inventário de Dados:
  - 10 casos respondidos pelas Secretarias;
  - o acesso Wi-Fi da TI.

  O inventário descreve o tratamento, não as pessoas atendidas: **nenhum dado de cidadão entra no sistema**. A carga é feita por `scripts/carga_inventario.py`, que só aceita base vazia.
- **Seletor demonstrativo de servidor:** exibe papéis e números dos Registros para orientar o passeio. É exclusivo da demonstração e será removido quando houver login real.
- **Não autorizado para uso em produção.** A implantação cabe à TI, após o recebimento.

## Branches

- `main` está em `ec9a703`.
- A versão de avaliação da T.I. está na branch `lote-20-carga-form1`. Esta referência muda quando a branch for incorporada à `main`. As branches `lote-16-pente-fino` a `lote-19-preparo-carga` registram etapas anteriores.

## Documentos de arquitetura

O SAD 10 (REV17) está em [docs/arquitetura/sad/](docs/arquitetura/sad/). Os SADs 00 a 09 e o ADR 000 ficam fora do Git até a seleção das revisões e a revisão para publicação.

## Como instalar e testar

Ver [Instalação e execução](docs/operacao/INSTALACAO.md) e [Estratégia de testes](docs/contexto/testing.md).

A máquina virtual de testes da T.I. é instalada seguindo o `INSTALACAO_UBUNTU.md`, que acompanha o pacote entregue por meio institucional.

## Histórico

Os registros datados de cada lote, até 29/11/2026, estão em [docs/historico/README_HISTORICO_ATE_2026-11-29.md](docs/historico/README_HISTORICO_ATE_2026-11-29.md).

## Contato

Encarregado de Dados (DPO) da Prefeitura de Hortolândia: lgpd@hortolandia.sp.gov.br
