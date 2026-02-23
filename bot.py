import discord
import anthropic
import os

DISCORD_TOKEN = os.environ.get("DISCORD_TOKEN")
CLAUDE_API_KEY = os.environ.get("CLAUDE_API_KEY")
```

This tells Python to look for your keys in environment variables instead of having them written in the code. You'll set those variables in Render later.

Also double check your **requirements.txt** and make sure it only contains:
```
discord.py
anthropic
cpcoj5-qZUI9rE2eXS5GQxomkPIwLQm7sAg-uXU9aAAA"

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)
anthropic_client = anthropic.Anthropic(api_key=CLAUDE_API_KEY)

@client.event
async def on_ready():
    print(f"Bot is online as {client.user}")

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    response = anthropic_client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        messages=[{"role": "user", "content": message.content}]
    )

    await message.channel.send(response.content[0].text)

client.run(DISCORD_TOKEN)
