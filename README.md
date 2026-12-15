# 🎲 DiceBot

**Versão: 1.0.0**

Bot de rolagem de dados para RPG no Discord, desenvolvido em Python utilizando a biblioteca discord.py.

## 📌 Sobre o projeto

O DiceBot é um bot desenvolvido para facilitar as rolagens de dados durante sessões de RPG de mesa no Discord.

Por meio de comandos Slash, os jogadores podem realizar diferentes tipos de rolagens, combinar grupos de dados e aplicar modificadores em uma única expressão.

## 🛠️ Tecnologias utilizadas

- **Python** — linguagem utilizada no desenvolvimento.
- **discord.py** — biblioteca responsável pela integração com o Discord.
- **Discord API** — comunicação com a plataforma por meio de comandos Slash.

## ⚙️ Funcionalidades

- Verificação de disponibilidade do bot.
- Rolagem de diferentes tipos de dados.
- Suporte a múltiplos grupos de dados na mesma expressão.
- Aplicação de modificadores positivos e negativos.
- Identificação do maior e menor resultado.
- Validação de expressões e valores inválidos.
- Limites de utilização para evitar rolagens excessivas.

## 🎲 Comandos

| Comando | Descrição |
|---|---|
| `/online` | Verifica se o bot está funcionando. |
| `/dados` | Realiza uma rolagem de dados com base em uma expressão. |

### Exemplos de rolagem

| Expressão | Descrição |
|---|---|
| `1d20` | Rola um dado de 20 lados. |
| `2d20+5` | Rola dois dados de 20 lados e adiciona 5. |
| `1d20+1d6` | Rola um d20 e um d6. |
| `2d20+1d8-3` | Rola dois d20 e um d8, aplicando -3. |

## 🔒 Validações e limites

- Máximo de 100 dados por rolagem.
- Modificador acumulado entre -1000 e +1000.
- Quantidade de dados e lados devem ser valores positivos.
- Expressões inválidas são rejeitadas antes da execução da