# Projekt 3 – Tři automatizované testy (Playwright)

Finální projekt č. 3 z kurzu Engeto Testing Academy.

Automatizované testy pro webovou stránku knihkupectví **Luxor** (https://www.luxor.cz/),
napsané v Pythonu pomocí frameworku **Playwright** a pluginu **pytest-playwright**.

## Testy

| Test | Co ověřuje |
|---|---|
| `test_luxor_cookies` | Po odmítnutí cookies okno zmizí. |
| `test_luxor_vyhledavani` | Vyhledání knihy „Harry Potter a Kámen mudrců“ zobrazí stránku výsledků a hledaná kniha je mezi nimi. |
| `test_luxor_pridani_do_kosiku` | Po kliknutí na „Do košíku“ se zobrazí potvrzení a počet v košíku se změní z 0 na 1. |

Všechny testy používají fixture `page_luxor`, která před každým testem otevře prohlížeč,
načte stránku Luxor a odmítne cookies. Každý test tak začíná ve stejném výchozím stavu.

## Spuštění

```
pip install pytest-playwright
playwright install
pytest test_luxor.py
```

Na Windows případně: `py -m pytest test_luxor.py`

Testy se spouštějí ve viditelném okně prohlížeče (Chromium) se zpomalením,
aby byl průběh testu vidět. Test košíku nic neobjednává, košík zaniká se zavřením prohlížeče.

Autor: Bc. Kateřina Jančářová
