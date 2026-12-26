# Story Unstuck

> [!IMPORTANT]
> **Based on Save Garage by NotHGM (https://github.com/NotHGM/save-garage)**
>
> This is a **modified version** of Save Garage, **not the official one**. NotHGM does not make, check or support it.
> The official project and its releases are at https://github.com/NotHGM/save-garage.
>
> Modified in December 2026. Licence: GNU GPL v3 with the additional terms in [NOTICE](NOTICE). Original code (C) 2026 NotHGM and the others listed there.
> People who like the original can support it at https://savegarage.dev/support.

*English first. [Version française plus bas](#version-française).*

## What this repository adds: both fixes together

**The bug**: if a vehicle Moses asked for is destroyed, its job stays stuck and the rest of Moses' story is frozen.

**Two switches**, in the **Completion** tab, under **Story fixes**:

1. "A lost Moses vehicle job won't reopen": the Yosemite 1500.
2. "Another lost Moses vehicle job won't reopen": the other six vehicles. It only appears when the save shows one.

### What is written to the save (three sections, nothing else)

| Section | Change |
|---|---|
| ScriptAmbientObjective | The job returns to the active list, with Flags 0, State 2 and the time of the other open objectives. |
| Discovery | State 192 → 64, and the job is added to both discovery lists. |
| ScriptGameCompletion | The job's "completed" record is removed. |

The save is read back after writing: if anything else changed, the fix is refused.

### Changed files

| File | Change |
|---|---|
| `engine/moseslost.py` | Detects the stuck job, edits the save and checks the result. |
| `engine/storyfixes.py` | Registers the fix. |
| `ui/app.js` | Adds the switch and its texts. |
| `tests/test_moseslost_170.py` | Tests for the fix. |
| `engine/mosesany.py` | The second fix, for the other six vehicles. |

### Test status

The Yosemite edits were tested on a PS5. **The edits for the other six vehicles were never tried on a console.** Keep a copy of your save.

### Running from source

- Windows: `scripts\run_from_source.bat`
- macOS and Linux: `scripts/run_from_source.sh`

### Licence and credits

GNU GPL v3 with the additional terms in [NOTICE](NOTICE); full text in [LICENSE](LICENSE). The authors of the original project are listed in [CREDITS.md](CREDITS.md).

The game images included in the app are © Rockstar Games / Take-Two Interactive and are not covered by the GPL (see [ui/art/CREDITS.md](ui/art/CREDITS.md)). This tool is not made, approved or endorsed by Rockstar Games or Take-Two Interactive. Story mode only.

### Personal data

Never publish a save file or a backup: it holds your PlayStation account ID.

### Tested on a PS5 (26 December 2026)

**Yosemite-only fix**

The job is back on the map:

![The job is back on the map](docs/media/yosemite-1-map.jpg)

The Yosemite is back, on the tow truck:

![The Yosemite is back, on the tow truck](docs/media/yosemite-2-car.jpg)

Picked up: the game asks to deliver it to Moses:

![Picked up: the game asks to deliver it to Moses](docs/media/yosemite-3-deliver.jpg)

**Any-vehicle fix, tried with the Yosemite**

The job is back on the map:

![The job is back on the map](docs/media/any-vehicle-1-map.jpg)

The Yosemite is back, on the tow truck:

![The Yosemite is back, on the tow truck](docs/media/any-vehicle-2-car.jpg)

Picked up: the game asks to deliver it to Moses:

![Picked up: the game asks to deliver it to Moses](docs/media/any-vehicle-3-deliver.jpg)

### How this work was carried out

**I led this project from start to finish. Claude Code (model: Claude Sonnet 5.6) wrote 90% of the code: I wrote and
modified only a tiny fraction of the code.**

**My role: what to fix, how to fix it, and how to prove it**

I encountered the bug on my PS5, reported it (ticket 699), and gave Claude Code an extremely detailed written set of
specifications:

- **The diagnosis**: the request in question, its ID, and what the frozen save file shows.
- **The fix itself**: the three parts of the save file to modify, the exact fields and values, what to add, what to
  remove, and what to leave untouched. It was based on a modification I had already tested on my PS5.
- **Safeguards**: only act on the exact frozen state, one request at a time; do nothing if in doubt; re-read the save
  file after writing and mark the fix as experimental.
- **The proof**: a test that fails without the fix, a section-by-section comparison, the entire suite of tests, and a
  console test before any pull request.
- **The plan**: first a fix for Yosemite, then automatic detection among Moses's seven requests, then both combined.
- **Release**: a unique name and logo, credit to the original project, English and French, and nothing to be sent to
  the original project without my approval.

**Claude Code's contribution**

- It wrote 90% of the code.
- It helped me with all the tests, noting down every result and piece of information I provided, backup after backup.
- It tested alongside me and helped implement all the suggested fixes provided by @NotHGM, @StackTheFennec, and myself.
- It was a huge help in detecting, identifying, and verifying the areas responsible for the error in my save files from
  before and after the bug occurred.

This code was tested on a PS5 on 26 December 2026: the Yosemite came back at its original spot and could be picked up. **Delivery works**: in an earlier test on the same PS5, with the same three edits made by hand, the Yosemite was delivered to Moses and both purple vehicle markers disappeared. It was the last vehicle on Moses' list in that save, so the Sultan was then given. The fix writes exactly those edits; the delivery was not replayed with the code itself.

---

# Version française

**Basé sur Save Garage de NotHGM.** Ceci est une **version modifiée**, **pas la version officielle**. NotHGM ne la fait pas, ne la vérifie pas et ne la soutient pas. Modifiée en décembre 2026.

## Ce que ce dépôt ajoute : les deux correctifs réunis

**Le bug** : si un véhicule demandé par Moses est détruit, sa demande reste bloquée et la suite de Moses est figée.

**Deux interrupteurs**, dans l'onglet **Completion**, bloc **Story fixes** :

1. « A lost Moses vehicle job won't reopen » : la Yosemite 1500.
2. « Another lost Moses vehicle job won't reopen » : les 6 autres véhicules. Il n'apparaît que si la sauvegarde en montre un.

### Ce qui est écrit dans la sauvegarde (trois sections, rien d'autre)

| Section | Changement |
|---|---|
| ScriptAmbientObjective | La demande revient dans la liste active, avec Flags 0, State 2 et l'heure des autres objectifs ouverts. |
| Discovery | État 192 → 64, et la demande est ajoutée aux deux listes de découverte. |
| ScriptGameCompletion | L'entrée « terminée » de la demande est supprimée. |

Après écriture, la sauvegarde est relue : si autre chose a changé, le correctif est refusé.

### Fichiers modifiés

| Fichier | Changement |
|---|---|
| `engine/moseslost.py` | Détecte le blocage, modifie la sauvegarde et vérifie le résultat. |
| `engine/storyfixes.py` | Déclare le correctif. |
| `ui/app.js` | Ajoute l'interrupteur et ses textes. |
| `tests/test_moseslost_170.py` | Tests du correctif. |
| `engine/mosesany.py` | Le second correctif, pour les 6 autres véhicules. |

### État des essais

Les modifications de la Yosemite ont été testées sur PS5. **Celles des 6 autres véhicules n'ont jamais été essayées sur console.** Gardez une copie de la sauvegarde.

### Lancer depuis le code source

- Windows: `scripts\run_from_source.bat`
- macOS et Linux: `scripts/run_from_source.sh`

### Licence et crédits

GNU GPL v3 avec les conditions supplémentaires de [NOTICE](NOTICE), texte complet dans [LICENSE](LICENSE). Les auteurs du projet d'origine sont listés dans [CREDITS.md](CREDITS.md).

Les images du jeu incluses dans l'application sont © Rockstar Games / Take-Two Interactive et ne sont pas couvertes par la GPL. Cet outil n'est ni fait, ni approuvé, ni soutenu par Rockstar Games ou Take-Two Interactive. Mode histoire uniquement.

### Données personnelles

Ne publiez jamais une sauvegarde ni sa copie : elle contient votre identifiant PlayStation.

### Testé sur une PS5 (26 décembre 2026)

**Correctif Yosemite seul**

La mission est revenue sur la carte :

![La mission est revenue sur la carte](docs/media/yosemite-1-map.jpg)

La Yosemite est revenue, sur la dépanneuse :

![La Yosemite est revenue, sur la dépanneuse](docs/media/yosemite-2-car.jpg)

Récupérée : le jeu demande de la livrer à Moses :

![Récupérée : le jeu demande de la livrer à Moses](docs/media/yosemite-3-deliver.jpg)

**Correctif « tous les véhicules », essayé avec la Yosemite**

La mission est revenue sur la carte :

![La mission est revenue sur la carte](docs/media/any-vehicle-1-map.jpg)

La Yosemite est revenue, sur la dépanneuse :

![La Yosemite est revenue, sur la dépanneuse](docs/media/any-vehicle-2-car.jpg)

Récupérée : le jeu demande de la livrer à Moses :

![Récupérée : le jeu demande de la livrer à Moses](docs/media/any-vehicle-3-deliver.jpg)

### Comment ce travail a été réalisé

**J'ai dirigé ce travail du début à la fin. Claude Code (modèle : Claude Sonnet 5.6) a écrit 90 % du code : je n'ai
écrit et modifié qu'une infime partie du code.**

**Ma part : quoi corriger, comment le corriger et comment le prouver**

J'ai rencontré le bug sur ma PS5, je l'ai signalé (ticket 699) et j'ai donné à Claude Code un cahier des charges écrit
extrêmement détaillé :

- **Le diagnostic** : la demande concernée, son identifiant et ce que montre la sauvegarde bloquée.
- **La correction elle-même** : les trois parties de la sauvegarde à modifier, les champs et valeurs exacts, quoi
  ajouter, quoi supprimer et quoi ne pas toucher. Elle reposait sur une modification que j'avais déjà testée sur ma PS5.
- **Les garde-fous** : n'agir que sur l'état de blocage exact, une demande à la fois, ne rien faire en cas de doute,
  relire la sauvegarde après écriture et marquer le correctif comme expérimental.
- **La preuve** : un test qui échoue sans le correctif, une comparaison section par section, toute la suite de tests et
  un essai sur console avant toute pull request.
- **Le plan** : d'abord un correctif pour la Yosemite, puis la détection automatique parmi les sept demandes de Moses,
  puis les deux réunis.
- **La publication** : un nom et un logo propres, la mention du projet d'origine, l'anglais et le français, et rien à
  envoyer au projet d'origine sans mon accord.

**La part de Claude Code**

- Il a écrit 90 % du code.
- Il m'a assisté pour l'ensemble des tests, en notant chaque résultat et chaque information que je lui ai fournis,
  sauvegarde après sauvegarde.
- Il a testé avec moi et a aidé à rendre fonctionnel l'ensemble des idées de corrections données par @NotHGM,
  @StackTheFennec et moi-même.
- Il m'a énormément aidé à détecter, identifier et vérifier les zones responsables de l'erreur, sur mes sauvegardes
  d'avant et d'après le bug.

Ce code a été testé sur une PS5 le 26 décembre 2026 : la Yosemite est revenue à son emplacement d'origine et a pu être récupérée. **La livraison fonctionne** : lors d'un essai précédent sur la même PS5, avec les trois mêmes modifications faites à la main, la Yosemite a été livrée à Moses et les deux repères violets du véhicule ont disparu. C'était le dernier véhicule demandé par Moses dans cette sauvegarde, la Sultan a donc ensuite été donnée. Le correctif écrit exactement ces modifications ; la livraison n'a pas été rejouée avec le code lui-même.
