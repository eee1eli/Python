import os
import json
import re
import importlib
import sys
from pathlib import Path

BASE_DIR = Path(__file__).parent.resolve()

if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))


def get_file_info(file_name):
    file_path = BASE_DIR / file_name

    if not file_path.exists():
        return None

    size = os.path.getsize(file_path)

    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    chars = len(content)

    sentences = re.split(r'(?<=[.!?])\s*', content.strip())
    sentences = [s.strip() for s in sentences if s.strip()]

    return {
        "size": size,
        "chars": chars,
        "sentences": sentences,
        "full_content": content
    }


def main():
    try:
        conf_path = BASE_DIR / 'config.json'
        with open(conf_path, 'r', encoding='utf-8') as f:
            cfg = json.load(f)
    except FileNotFoundError:
        print("Помилка: Конфігураційний файл не знайдено.")
        return

    info = get_file_info(cfg['file_name'])
    if not info:
        print(f"Помилка: Файл {cfg['file_name']} відсутній.")
        return

    try:
        translator_mod = importlib.import_module(f"translator_module.{cfg['module_name']}")
    except ImportError:
        print(f"Помилка: Модуль {cfg['module_name']} не знайдено.")
        return

    if not info['sentences']:
        print("Помилка: У файлі немає речень.")
        return

    lang_orig = translator_mod.LangDetect(info['sentences'][0], set="lang")

    print(f"Назва файлу: {cfg['file_name']}")
    print(f"Розмір файлу: {info['size']} байт")
    print(f"Кількість символів: {info['chars']}")
    print(f"Кількість речень: {len(info['sentences'])}")
    print(f"Мова тексту: {lang_orig}")
    print("-" * 30)

    try:
        max_s = int(cfg.get('max_sentences', len(info['sentences'])))
    except:
        max_s = len(info['sentences'])

    count_to_translate = min(len(info['sentences']), max_s)
    text_to_translate = " ".join(info['sentences'][:count_to_translate])

    try:
        translated = translator_mod.TransLate(text_to_translate, "auto", cfg['target_lang'])

        if cfg['output'] == "screen":
            print(f"Мова перекладу: {cfg['target_lang']}")
            print(f"Використаний модуль: {cfg['module_name']}")
            print(f"Результат:\n{translated}")

        elif cfg['output'] == "file":
            base_name = os.path.splitext(cfg['file_name'])[0]
            out_file_name = f"{base_name}_{cfg['target_lang']}.txt"

            with open(BASE_DIR / out_file_name, 'w', encoding='utf-8') as f:
                f.write(translated)

            print("Ok")

    except Exception as e:
        print(f"Виникла помилка при перекладі: {e}")


if __name__ == "__main__":
    main()