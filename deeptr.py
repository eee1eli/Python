from translator_module import module3

def demo_deep_translator():
    print("="*60)
    print(f"{'ДЕМОНСТРАЦІЯ МОДУЛЯ 3':^60}")
    print("="*60)

   
    original_text = "Стів хотів, щоби я написав його біографію."
    target_lang = "et"
    
    print(f"\nТTransLate:")
    translated = module3.TransLate(original_text, "auto", target_lang)
    print(f"Оригінал: {original_text}")
    print(f"Переклад ({target_lang}): {translated}")

     
    print(f"\nLangDetect:")
    print(f"Повна інформація: {module3.LangDetect(original_text, set='all')}")

    
    print(f"\nCodeLang:")
    print(f"Код для 'estonian'  -> {module3.CodeLang('estonian')}")
    print(f"Назва для 'en'      -> {module3.CodeLang('en')}")

    print(f"\nLanguageList (вивід на екран):")
    
    module3.LanguageList(out="screen", text="Допобачення")

    print("\n" + "="*60)
    print(f"{'Демонстрацію завершено успішно':^60}")
    print("="*60)

if __name__ == "__main__":
    demo_deep_translator()