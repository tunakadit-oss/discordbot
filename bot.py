# Gerekli kütüphaneleri projeye ekliyoruz.
import discord  # Discord ile çalışmamızı sağlayan ana kütüphane.
from discord.ext import commands 
import random 

# Botun mesajları görmesi ve onlara tepki vermesi için izin ayarları yapıyoruz.
intents = discord.Intents.default()  # Varsayılan izin ayarlarını alıyoruz.
intents.message_content = True  # Botun mesaj içeriklerini görmesine izin veriyoruz.

# Botumuzu başlatıyoruz.
bot = commands.Bot(command_prefix='$', intents=intents)
# $ işareti, komutlarımızın başına yazmamız gereken özel bir işarettir.
# Örneğin, bir komut çağırmak için "$hello" yazmamız gerekir..

# Bot Discord'a bağlandığında çalışacak bir kod yazıyoruz.
@bot.event  # Bu, belirli olaylar olduğunda çalışan kod parçalarını belirtmek için kullanılır.
async def on_ready():  # Bot Discord'a başarıyla bağlandığında çalışacak olan kod.
    print(f'{bot.user} olarak giriş yaptık')  # Konsolda, bot

# Bot için bir komut ekliyoruz.
@bot.command()  # Botun anlayacağı bir komut oluşturuyoruz.
async def hello(ctx):  # "hello" adında bir komut. Kullanıcı "$hello" yazdığında bu çalışır.
    await ctx.send(f'Merhaba {bot.user}! Ben bir botum!')
    # Kullanıcının yazdığı yere (sohbet ekranına) mesaj gönderir:
    # "Merhaba [botun adı]! Ben bir botum!"

# Başka bir komut ekliyoruz: Bu komut, bir kişinin Discord sunucusuna ne zaman katıldığını gösterir.
@bot.command()  # Bot için yeni bir komut oluşturuyoruz.
async def joined(ctx, member: discord.Member):  
    """Bir kişinin sunucuya ne zaman katıldığını söyler."""
    # Kullanıcı "$joined @kisiadi" yazarsa, bu komut çalışır.
    await ctx.send(f'{member.name} joined {discord.utils.format_dt(member.joined_at)}')
    # Örneğin: "Ahmet joined 5 Aralık 2024"
@bot.command()
async def cevre_gorevi(ctx):
    gorevler = [
    "Bugün 10 dakika boyunca dışarıda çöpleri topla! ♻️",
    "Evde plastik yerine kağıt kullanmaya çalış! 📜",
    "Kompost yapmak için eski yemekleri sakla! 🥕"
    ]
    gorev = random.choice(gorevler)
    await ctx.send(f"Bugünün çevre görevi: {gorev}")

@bot.command()
async def kirlilik_nedir(ctx) :
    await ctx.send(f'Kirlilik,çevreye zararlı maddelerin yayılıp doğal dengeyi tehdit etmesidir.')
bot.run("TOKENI BURAYA GİRİNİZ")
