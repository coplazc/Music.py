import discord
from discord.ext import commands
import wavelink
import os

# إعدادات البوت (تم تفعيل جميع الـ Intents)
bot = commands.Bot(command_prefix="!", intents=discord.Intents.all())

@bot.event
async def on_ready():
    print(f'البوت {bot.user} جاهز! جارٍ الاتصال بـ Lavalink...')
    
    # عقدة الاتصال (تأكد من اختيار رابط يعمل جيداً)
    node = wavelink.Node(uri="https://lavalink.svhardware.us", password="youshallnotpass")
    
    await wavelink.Pool.connect(client=bot, nodes=[node])
    print('تم الاتصال بـ Lavalink بنجاح!')

@bot.command()
async def come(ctx):
    if ctx.author.voice:
        # الاتصال بالقناة الصوتية
        await ctx.author.voice.channel.connect(cls=wavelink.Player)
        await ctx.send("تم الاتصال بالقناة!")
    else:
        await ctx.send("يجب أن تكون في قناة صوتية أولاً!")

@bot.command()
async def play(ctx, *, search: str):
    player = ctx.guild.voice_client
    if not player: 
        return await ctx.send("يجب أن يدخل البوت للقناة أولاً!")
    
    # البحث عن الأغنية وتشغيلها
    tracks = await wavelink.Playable.search(search)
    if tracks:
        await player.play(tracks[0])
        await ctx.send(f"جاري تشغيل: {tracks[0].title}")
    else:
        await ctx.send("لم أجد نتائج لهذا البحث.")

# تشغيل البوت باستخدام التوكن من إعدادات البيئة (أماناً لك)
bot.run(os.environ['TOKEN'])
