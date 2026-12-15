import os
import discord
from random import randint
from discord import app_commands


class DiceBot(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        super().__init__(intents=intents)

        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()

    async def on_ready(self):
        print(f"Bot conectado: {self.user}")


bot = DiceBot()

#Comando de verificação do bot. Verifica se ele está online.
@bot.tree.command(name="online", description="Verifica se o bot está funcionando.")
async def online(interaction: discord.Interaction):
    await interaction.response.send_message("Tudo funcionando! 🎲")


#Comando de rolagem de dados.
@bot.tree.command(name="dados", description="Rolagem de dados.")
async def dados(interaction: discord.Interaction, expressao: str):

    #Inicializa as listas que armazenam os resultados.
    resultado_geral = []
    resultado_somado = []
    resultado_formatado = []
    maior = None
    menor = None

    modificador = 0

    quantidade_total = 0

    #Normaliza a expressão para facilitar sua análise.
    expressao_original = expressao
    expressao = expressao.lower()
    expressao = expressao.replace(" ", "")
    expressao = expressao.replace("-", "+-")
    rolagens = expressao.split("+")


    for rolagem in rolagens:
        if not rolagem:
            await interaction.response.send_message("Não foi encontrado um número válido para o modificador. Tente novamente.")
            return

        if rolagem == "-":
            await interaction.response.send_message("Não foi encontrado um número válido para o modificador. Tente novamente.")
            return

        if "d" in rolagem:
            partes = rolagem.split("d")

            if len(partes) != 2:
                await interaction.response.send_message("Não conseguimos encontrar valores válidos para a rolagem de dados. Tente novamente.")
                return
            
            #Converte a quantidade e os lados para números inteiros.
            try:
                quantidade = int(partes[0])
                lados = int(partes[1])

            except ValueError:
                await interaction.response.send_message("O valor não foi reconhecido como número. Tente novamente.")
                return

            if quantidade <= 0 or lados <= 0:
                await interaction.response.send_message("A quantidade de dados e os lados devem ser maiores que zero. Tente novamente.")
                return
            quantidade_total += quantidade

            

            
            if quantidade_total > 100:
                await interaction.response.send_message("O valor de dados foi excedido. Limite de 100 dados por vez.")
                return

            resultado_atual = []
            for n in range(quantidade):
                dado = randint(1, lados)
                resultado_atual.append(dado)

            #Calcula a soma dos dados de cada grupo.
            total_sum = sum(resultado_atual)
        
            resultado_geral.append(resultado_atual)        
            resultado_somado.append(total_sum)

        else:
            try:
                modificador += int(rolagem)

            except ValueError:
                await interaction.response.send_message("O valor do modificador precisa ser um número inteiro. Tente novamente.")
                return

    if modificador > 1000 or modificador < -1000:
        await interaction.response.send_message("O valor de modificador foi excedido. Limite de 1000 por vez.")
        return

    if not resultado_geral:
        await interaction.response.send_message("Não foi encontrado nenhum dado válido. Tente novamente.")
        return


    #Identifica o maior e o menor resultado entre todos os dados.
    for grupo in resultado_geral:
        for dado in grupo:
            if maior is None:
                maior = dado
                menor = dado
            if dado > maior:
                maior = dado
            if dado < menor:
                menor = dado  

    #Formata os resultados de cada grupo para a exibição no Discord.
    for grupo in resultado_geral:
        dados_texto = ", ".join(map(str, grupo))
        resultado_formatado.append(dados_texto)

     
    
    resultado_formatado = " | ".join(resultado_formatado)

    #Calcula a soma de todos os grupos de dados.
    total_sum = sum(resultado_somado) + modificador

    if quantidade_total > 1:
        await interaction.response.send_message(f"O resultado da rolagem de {expressao_original} foi de: {resultado_formatado}\nA soma total é de {total_sum}\nO maior resultado foi de {maior}\nO menor resultado foi de {menor}")
    else:   
        await interaction.response.send_message(f"O resultado da rolagem de {expressao_original} foi de: {resultado_formatado}\nA soma total é de {total_sum}")

token = os.getenv("DISCORD_TOKEN")

if not token:
    raise RuntimeError("A variável DISCORD_TOKEN não foi configurada.")

bot.run(token)
