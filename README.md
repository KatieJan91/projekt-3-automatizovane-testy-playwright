# Projekt 3 – Tři automatizované testy (Playwright)

Finální projekt č. 3 z kurzu Engeto Testing Academy.

Automatizované testy pro webovou stránku knihkupectví **Luxor** (https://www.luxor.cz/),
napsané v Pythonu pomocí frameworku **Playwright** a pluginu **pytest-playwright**.

## Testy

| Test | Co ověřuje |
|---|---|
| `test_luxor_cookies` | Po odmítnutí cookies okno zmizí. |
| `test_luxor_vyhledavani` | Vyhledání knihy „Harry Potter a Kámen mudrců“ zobrazí stránku výsledků a hledaná kniha je mezi nimi. |
| `test_luxor_pridani_do_kosiku` | Košík je na začátku prázdný, po kliknutí na „Do košíku“ se zobrazí potvrzení a počet v košíku se změní na 1. |

Všechny testy používají fixture `page_luxor`, která před každým testem otevře stránku Luxor
a odmítne cookies. Každý test tak začíná ve stejném výchozím stavu.

Kontroly jsou psané pomocí `expect`, který na prvek chvíli počká, než se načte nebo změní.
Díky tomu jsou testy stabilní (ověřeno opakovaným spuštěním 10× za sebou).

## Spuštění

```
pip install pytest-playwright
playwright install
pytest test_luxor.py
```

Na Windows případně: `py -m pytest test_luxor.py`

Testy běží na pozadí (headless). Pro zobrazení prohlížeče a zpomalení průběhu:

```
pytest test_luxor.py --headed --slowmo 1000
```

Test košíku nic neobjednává, košík zaniká se zavřením prohlížeče.

Autor: Bc. Kateřina Jančářová
