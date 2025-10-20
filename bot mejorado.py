

import discord
import asyncio
import random # <--- ¡Nuevo módulo necesario!





# --- 1. CONFIGURACIÓN ---

# La variable intents almacena los privilegios del bot. 
# Activamos message_content para leer el contenido de los mensajes.
intents = discord.Intents.default()
intents.message_content = True 
# Crea la instancia del cliente/bot
client = discord.Client(intents=intents)


# --- 2. EVENTOS DEL BOT ---

@client.event
async def on_ready():
    """
    Se ejecuta cuando el bot se conecta y está listo.
    """
    print(f'Hemos iniciado sesión como {client.user}')

@client.event
async def on_message(message):
    """
    Se ejecuta cada vez que se envía un mensaje que el bot puede ver.
    """
    # **Crucial:** Ignora los mensajes que envía el propio bot.
    if message.author == client.user:
        return
        
    # El contenido del mensaje se convierte a minúsculas y se divide en partes
    content = message.content.lower().split()
    
    # --- Comandos Existentes ---
    
        
    
    if message.content.startswith('$hello'):
        await message.channel.send(f"¡Hola {message.author.display_name} como estas pon$ [bien, mal , mas o menos]")
        
    elif message.content.startswith('$bye'):
        await message.channel.send("\U0001f642 ¡Nos vemos!")
    elif message.content.startswith('$bien'):
        await message.channel.send("😊😎 super me siento alegre por ti ")
    elif message.content.startswith('$mal'):
        await message.channel.send("😥😥 por que estas mal?, como puedo ayudarte pon $[consolandome,apoyandome]")
    elif message.content.startswith('$mas o menos'):
        await message.channel.send("🏎 okey espero que tengas un buen dia")
    elif message.content.startswith("$consolandome"):
        await message.channel.send("🏎 calmate eres una buena persona espero que te sientas mejor")
    
    
        
    # --- 🎲 Comando Piedra, Papel o Tijera ---
    
    elif message.content.startswith('$jugar'):
        # 1. Definir las opciones y la jugada del bot
        opciones = ["piedra", "papel", "tijera"]
        jugada_bot = random.choice(opciones)
        
        # 2. Verificar que el usuario haya dado una jugada válida
        if len(content) < 2 or content[1] not in opciones:
            # Si el comando es incompleto o incorrecto
            await message.channel.send(
                "Para jugar, usa: `$jugar [piedra | papel | tijera]`"
            )
            return

        # 3. Obtener la jugada del usuario
        jugada_usuario = content[1]
        
        # 4. Determinar el resultado
        
        # Empate
        if jugada_usuario == jugada_bot:
            resultado = f"¡Es un **Empate**! Ambos elegimos **{jugada_bot}**."
        
        # Ganador
        elif (jugada_usuario == "piedra" and jugada_bot == "tijera") or \
             (jugada_usuario == "papel" and jugada_bot == "piedra") or \
             (jugada_usuario == "tijera" and jugada_bot == "papel"):
            resultado = f"¡Has **Ganado**! Elegiste **{jugada_usuario}** y yo elegí **{jugada_bot}**."
            
        # Perdedor
        else:
            resultado = f"¡He **Ganado**! Elegí **{jugada_bot}** y tú elegiste **{jugada_usuario}**."
            
        # 5. Enviar el resultado al canal
        await message.channel.send(resultado)


# --- 3. INICIO DEL BOT ---

# **ACCIÓN REQUERIDA:** Asegúrate de que este token es correcto y que Message Content Intent está activado.
TOKEN ="" 

try:
    client.run(TOKEN) 
except discord.errors.LoginFailure:
    print("\n[ERROR FATAL] ¡Fallo de inicio de sesión! El token es incorrecto o inválido.")
except discord.errors.PrivilegedIntentsRequired:
    print("\n[ERROR FATAL] ¡Fallo de Intents! El 'Message Content Intent' NO está activado en el Portal de Desarrolladores.")
    print("Por favor, ve a la sección 'Bot' de tu aplicación y activa el 'Message Content Intent'.")

