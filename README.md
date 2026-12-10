# Balíky knižníc ctrlBOARD

Knižnice výrobcov s 3D modelmi sú príliš veľké, aby boli pribalené k programu [ctrlBOARD](https://github.com/palo-krnac/ctrlBOARD). Tu sú ako **balíky**: program si ich stiahne sám.

## Inštalácia

V programe: **Súbor → Balíky knižníc…**, vyber balík a stlač *Nainštalovať alebo aktualizovať*. Balík sa stiahne do priečinka tvojich knižníc (Súbor → Priečinok mojich knižníc) do vlastného podpriečinka a knižnice sa hneď načítajú. Tam istým oknom sa balík odstráni.

Ručne: stiahni súbory balíka z [Releases](../../releases) a ulož ich do podpriečinka v priečinku svojich knižníc.

## Ako to funguje

- `index.json` je zoznam balíkov, ktorý program číta. Pri každom súbore je adresa, veľkosť a kontrolný súčet SHA-256; program súbor po stiahnutí overí a pri nezhode nenainštaluje nič.
- Súbory balíkov Würth sú prílohy vydaní (Releases) tohto repozitára; súbory balíka fabrika sú priamo v priečinku `packs/fabrika`.
- Balík môže obsahovať len knižnice (`.ctrllib`), ich 3D modely (`.ctrlmodels`) a texty licencií (`.pdf`, `.md`, `.txt`). Nič spustiteľné.
- Balíky vyrába postup **Packs** v GitHub Actions (spúšťa sa ručne): zostaví prevodník z ctrlBOARD, prevedie knižnicu výrobcu pre KiCad, vydá súbory a zapíše ich do `index.json`.

## Balíky

| Balík | Obsah | Licencia | Zdroj |
| --- | --- | --- | --- |
| Würth Elektronik (šesť balíkov podľa druhu: konektory; cievky a transformátory; kondenzátory a ďalšie pasívne súčiastky; LED a optoelektronika; spínače, tienenie a montážne diely; napájacie moduly, rádio a snímače) | súčiastky s 3D modelmi | licenčné podmienky Würth Elektronik eiSos, súbor `License_Terms_WE_KiCad_library.pdf` v každom balíku | https://github.com/WurthElektronik/KiCad-Library |

| fabrika | knižnica Pavla Krnáča: konektory, moduly ESP, pasívne a výkonové súčiastky, krabičky a ďalšie, s 3D modelmi | CC BY 4.0, súbor `LICENSE.txt` v balíku | súbory sú v priečinku [`packs/fabrika`](packs/fabrika) tohto repozitára |

Knižnice **nie sú pôvodné súbory výrobcov**: sú prevedené z ich knižníc pre KiCad do formátu ctrlBOARD. Pôvodné modely ostávajú vlastníctvom výrobcov a platia pre ne ich licenčné podmienky. Údaje overuj podľa datasheetu. Knižnice sú poskytované bez záruky.

## Formát `index.json`

```json
{
 "format": 1,
 "packs": [
  {
   "id": "Wurth_Elektronik",
   "title": "Würth Elektronik",
   "description": "…",
   "license": "…",
   "version": "2026.12.09",
   "files": [
    {"name": "Wurth_Capacitor.ctrllib", "url": "https://…", "size": 123456, "sha256": "…"}
   ]
  }
 ]
}
```

`id` je názov podpriečinka balíka. Zápis do zoznamu robí `tools/make_index.py`; balíky Würth delí podľa druhu `tools/wurth_packs.py`.
