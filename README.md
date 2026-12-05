# Sistema para Academias

Sistema de **agenda e gestão para academias**, pensado também para **instrutores autônomos**. É um projeto de aprendizado: o desenvolvedor pratica programação full stack atendendo a pedidos de uma "cliente" fictícia, a Marina, dona da Academia Eixo.

> **Status:** em planejamento. Ainda não há código. A Sprint 1 está em andamento.

## O que o sistema vai fazer

- Cadastrar alunos, instrutores e espaços (salas).
- Criar aulas com horário, instrutor, espaço e limite de vagas.
- Impedir conflitos de agenda (mesmo espaço ou mesmo instrutor ao mesmo tempo) e aulas lotadas.
- Inscrever e remover alunos das aulas.
- Mostrar a agenda da semana.
- Permitir o acesso apenas a usuários autorizados.

Funcionalidades mais avançadas (mensalidades, pagamentos, avisos automáticos, relatórios) chegam em sprints futuras, conforme os pedidos da cliente.

## Como o projeto funciona

O desenvolvimento segue uma simulação de cliente real, com sprints pequenas e critérios de aceite:

| Quem | Papel |
|---|---|
| **Cliente (Marina)** | Pede funcionalidades em linguagem de negócio. |
| **Sênior** | Revisa o código e orienta. |
| **Claude** | Explica conceitos e mantém a documentação. |
| **Desenvolvedor** | Decide como fazer e escreve o código. |

- Regras de colaboração e escolhas de tecnologia: [`GUIA.md`](GUIA.md)
- Histórico do que a cliente pediu: [`pedidos-do-cliente/`](pedidos-do-cliente/)

## Tecnologias planejadas

- **Python / Django** para as regras de negócio e o servidor
- **PostgreSQL** para os dados
- **HTML e CSS** (templates do Django) para as telas
- **JavaScript** apenas onde a tela precisar reagir sem recarregar

A escolha pode mudar ao longo do projeto. As decisões ficam registradas no `GUIA.md`.

## Contribuições, segurança e licença

Este é um projeto pessoal e **não aceita alterações de terceiros sem autorização prévia**. Veja o [`CONTRIBUTING.md`](CONTRIBUTING.md). Para relatar falhas de segurança, veja o [`SECURITY.md`](SECURITY.md).

O código é público apenas para consulta. **Todos os direitos são reservados**, conforme o [`LICENSE`](LICENSE).
