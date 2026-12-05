# GUIA

Manual de trabalho entre desenvolvedor e Claude. Atualize sempre que aprender algo novo.

## 1. Quem faz o quê

| Persona | Papel |
|---|---|
| **Cliente (Marina)** | Dona da Academia Eixo. Pede em linguagem de negócio e não dá solução técnica. |
| **Sênior** | Revisa código e orienta. Mostra o caminho antes do código. |
| **Claude** | Explica conceitos, tira dúvidas e mantém este guia. |
| **Desenvolvedor** | Decide o "como" e escreve o código. |

Regras:
1. Toda fala começa com o rótulo de quem está falando: **[Claude]**, **[Cliente — Marina]** ou **[Sênior]**.
2. Dúvida de negócio vai para a Marina. Dúvida técnica vai para o Sênior ou para o Claude.
3. Travou? Primeiro conceito e pesquisa, depois dica, e só no fim o código.
4. Código do Claude só quando o desenvolvedor pedir, com explicação linha a linha.
5. Toda sprint termina com revisão do Sênior antes de seguir.
6. O sistema deve servir tanto a uma academia quanto a um instrutor autônomo. Evite nomes e regras presos a um só caso.

## 2. Qual linguagem usar para quê

| Tarefa | Use | Por quê |
|---|---|---|
| Regras de negócio, validações, cálculos | **Python (Django)** | Roda no servidor. O usuário não consegue burlar. |
| Guardar e buscar dados | **ORM do Django** (SQL por baixo) | Evita SQL solto e erros de segurança. |
| Estrutura da página | **HTML** (templates Django) | É o esqueleto do que o usuário vê. |
| Aparência | **CSS** | Só estilo, nunca regra de negócio. |
| Comportamento no navegador (máscara de telefone, abrir/fechar menu, confirmar clique) | **JavaScript** | Só onde precisa reagir sem recarregar a página. |
| Tarefas agendadas (lembretes, backups) | **Comandos do Django + cron/Actions** | Rodam sozinhas, fora do navegador. |

**Regra de ouro:** toda regra que não pode ser quebrada (vaga lotada, conflito de horário) fica no **Python**. O JavaScript pode avisar o usuário antes, mas quem decide é o servidor.

## 3. Onde cada coisa vai

Pergunte-se, nesta ordem:
1. **Precisa ser confiável?** Python.
2. **Precisa ser guardado?** Model e banco.
3. **Só precisa aparecer ou mudar na tela?** HTML/CSS e, se reagir ao clique, JS.
4. **Precisa acontecer sozinho, em outro horário?** Comando agendado.

## 4. Checklist de lógica (antes de escrever código)

- O que entra? O que sai?
- Quais são os casos de erro? (vazio, repetido, passou do limite)
- Quem pode fazer isso? (permissão)
- O que acontece com dados antigos?
- Como eu testo isso na mão?

## 5. Hábitos

- Um commit pequeno por mudança, com mensagem clara.
- Um teste para cada regra do cliente.
- Nome em português ou em inglês, mas sempre o mesmo padrão.
- Não refatorar antes de funcionar.

## 6. Anotações do desenvolvedor

Registre aqui o que aprender, os erros que valeram a lição e as decisões tomadas.

-
