# Nota de atualização da arquitetura

Os SADs 01 a 09 e o ADR 000 registram a arquitetura como foi pensada em outubro de 2026. Foram mantidos como estavam. Este quadro aponta o que mudou depois. Em caso de divergência, valem o SAD 10 e o sistema atual.

O ADR 000 ocupa o lugar do SAD 00. O SAD 07 (Relatórios e Dashboards) não foi escrito. O painel está descrito no [SAD 10 (REV17)](SAD_10_DECISOES_DE_ARQUITETURA_REV17.md) e no próprio sistema.

| Documento | Seção | O que o SAD diz | O que vale hoje |
|---|---|---|---|
| ADR 000 e SADs 01–06, 08 e 09 | Capa e referências ao projeto | Usa a denominação anterior do sistema. | ZeloDados — Sistema Municipal de Governança e Proteção de Dados. |
| SAD 03 | 6.8 | Remete à hipótese de substituição do Encarregado. | Há um único Encarregado, sem substituto nem suplente, conforme a DA-46 do SAD 10. |
| SADs 03 e 09 | 6.10 e 37, respectivamente | Descrevem a administração técnica e a transferência em termos gerais. | A T.I., caso tenha interesse, administra contas, permissões, filas e prazos. Cada Secretaria responde pelo próprio conteúdo. O Encarregado acompanha para orientar. |
| SADs 08 e 09 | Referências à Cartilha | Mencionam a edição vigente ou remetem a capítulos. | Vale a Cartilha REV30.26. As referências são feitas por tópicos. |
| SAD 09 | 37.5 | Descreve o repositório da PoC como privado. | O repositório é público. Os artefatos restritos circulam em pacote separado. |
| SADs que mencionam conferência em campo | Conferência em campo | Descrevem a conferência em campo no desenho da governança. | A conferência em campo é uma proposta. A execução cabe a um membro do Comitê de outra Secretaria. O Encarregado orienta e acompanha por amostragem, sem atestar conformidade. |
