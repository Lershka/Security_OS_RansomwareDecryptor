# Дешифратор для Android Ransomware

## ВАЖНО

**НЕ запускать APK на своём устройстве!** Использовать только виртуальную машину или эмулятор Android.

## Описание

Инструмент для дешифрования файлов, зашифрованных Android ransomware приложением. Разработан на основе анализа APK файла вредоносного приложения.

## Процесс анализа APK

1. Переименовать APK в ZIP и извлечь `classes.dex`
2. Открыть в **Bytecode Viewer**
3. Найти класс (поиском по файлу) `FilesEncryptor` -> `AES`
```python
public void encrypt() throws Exception t
i
    if (!this.settings.getBoolean("FILES_WAS_ENCRYPTED", false) && this.isExternalStorageWri
        AesCrypt var3 = new AesCrypt("jndlasf074hr");
        Iterator var1 = this.filesToEncrypt.iterator();
    while(var1.hasNext()) {
        String var2 = (String)varl.next();
        var3.encrypt(var2, var2 + ".enc");
        (new File(var2)).delete();
    }
    Utils.putBooleanValue(this.settings, "FILES_WAS_ENCRYPTED", true);
}
```
4. Извлечь ключ и параметры шифрования

## Найденная информация

**Алгоритм шифрования:**
- AES-256/CBC/PKCS5Padding
- Ключ: `jndlasf074hr` -> SHA-256 хеш (32 байта)
- IV: нулевой вектор (16 байт `0x00`)
- Расширения зашифрованных файлов: `.enc`

## Установка

```bash
pip install pycryptodome
```

## Использование

### Дешифрование файла

```bash
# Расшифровать файл (создастся test.jpg в той же папке)
python decryptor.py -f test.jpg.enc
```

### Итог дешифрования файла test.jpg.enc

![Результат дешифрования](test.jpg)

```bash
# С указанием выходного файла
python decryptor.py -f test.jpg.enc -o restored.jpg
```

## Процесс создания дешифровщика

После анализа APK и извлечения ключа `jndlasf074hr` был создан Python скрипт:

1. Ключ обрабатывается через SHA-256 хеш для получения 32-байтного ключа AES-256
2. IV устанавливается как нулевой массив из 16 байт
3. Используется библиотека pycryptodome для AES дешифрования в режиме CBC
4. Применяется unpad для удаления PKCS5Padding
5. Расшифрованные данные сохраняются в файл

