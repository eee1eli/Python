from translator_module import module2

def demo():
    text = "Привіт, світ!"
    
    translated = module2.TransLate(text, "uk", "en")
    print(f"Переклад: {translated}")
    
    detected = module2.LangDetect(text)
    print(f"Детекція: {detected}")
    
    print(f"Код мови 'estonian': {module2.CodeLang('estonian')}")
    
    module2.LanguageList("screen", "Коло")  

if __name__ == "__main__":
    demo()