import asyncio
from translator_module import module1

async def main():
    res = await module1.TransLate("Привіт світ", "uk", "en")
    print(f"Переклад: {res}")

    det = await module1.LangDetect("Hello world", "all")
    print(f"Детекція: {det}")

    print("Генерація списку мов...")
    await module1.LanguageList("screen", "Yes")

if __name__ == "__main__":
    asyncio.run(main())