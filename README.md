# Mini Shell FS – Outils de fichiers en ligne de commande (Python)

Ce projet est un petit interpréteur de commandes qui permet d’effectuer des opérations de base sur le système de fichiers (lister, changer de répertoire, créer/supprimer fichiers et dossiers, renommer, etc.) via des commandes textuelles, à la manière d’un mini shell.

## 🎯 Objectif
Mon but personnel est de me remettre dans mes bases en Python.
Le but de ce petit projet est de fournir une interface simple pour manipuler des répertoires et fichiers avec des commandes proches de celles d’un terminal (`dir`, `cd`, `mkdir`, `rmdir`, `rm`, `mkfile`, `ren`, `help`).

---

## 🗂️ Structure du code

Le script définit des fonctions correspondant à chaque commande puis boucle en continu pour lire l’entrée utilisateur :

- `dir(repertoire)` : liste les fichiers/dossiers d’un répertoire
- `cd(repertoire)` : change le répertoire courant et affiche son contenu
- `mkdir(repertoire)` : crée un dossier
- `rmdir(repertoire)` : supprime un dossier **vide**
- `rm(fichier)` : supprime un fichier
- `mkfile(fichier, content)` : crée/écrase un fichier avec le contenu fourni
- `ren(old_name, new_name)` : renomme fichier/dossier
- `help()` : affiche l’aide
- `main()` : boucle interactive (lecture des commandes)

> ⚠️ La boucle utilise `while (0!=1)` (boucle infinie) et ne propose pas de commande pour quitter. Utilise `Ctrl+C` pour interrompre l’exécution.

---

## ✅ Prérequis

- **Python** 3.8 ou supérieur (recommandé)
- Accès en lecture/écriture au système de fichiers dans le répertoire courant
- Système : Windows, macOS ou Linux (les fonctions `os` sont multiplateformes)

---

## 🚀 Installation & exécution

1. Sauvegarde le code dans un fichier, par exemple `mini_shell_fs.py`.
2. Dans un terminal, positionne-toi dans le dossier du script.
3. Lance :

```bash
python mini_shell_fs.py
```

Tu verras l’invite :

```
Entrez une commande :
```

Entre ensuite les commandes décrites ci-dessous.

---

## 🔧 Commandes disponibles

- **Lister un répertoire**
  ```text
  dir <repertoire>
  ```
  - Par défaut (`dir` sans argument), liste le répertoire `"."` (courant).
  - Exemple : `dir Documents`

- **Changer de répertoire**
  ```text
  cd <repertoire>
  ```
  - Change le répertoire courant, puis affiche son contenu.
  - Exemple : `cd ..` ou `cd /tmp` (Linux/macOS) / `cd C:\Temp` (Windows)

- **Créer un répertoire**
  ```text
  mkdir <repertoire>
  ```
  - Exemple : `mkdir sauvegardes`

- **Supprimer un répertoire**
  ```text
  rmdir <repertoire>
  ```
  - Supprime uniquement les **répertoires vides**.
  - Exemple : `rmdir sauvegardes`

- **Supprimer un fichier**
  ```text
  rm <fichier>
  ```
  - Exemple : `rm notes.txt`

- **Créer/écrire un fichier**
  ```text
  mkfile <fichier>
  ```
  - Après la commande, le programme te demandera :
    ```
    Que voulez vous écrire :
    ```
  - Le fichier sera **écrasé** s’il existe déjà.
  - Exemple : `mkfile README.md`

- **Renommer**
  ```text
  ren <ancien_nom>
  ```
  - Le programme demandera ensuite :
    ```
    Nouveau nom :
    ```
  - Exemple : `ren ancien.txt` puis entrer `nouveau.txt`

- **Aide**
  ```text
  help
  ```

---

## ✍️ Exemples de session

```text
Entrez une commande : dir
# liste le contenu du répertoire courant

Entrez une commande : mkdir test
Entrez une commande : cd test
# affiche le contenu de test (probablement vide)

Entrez une commande : mkfile notes.txt
Que voulez vous écrire :
Liste des tâches pour demain.
# crée notes.txt avec ce contenu

Entrez une commande : dir
# montre notes.txt

Entrez une commande : ren notes.txt
Nouveau nom :
todo.txt
# notes.txt devient todo.txt

Entrez une commande : rm todo.txt
Entrez une commande : cd ..
Entrez une commande : rmdir test
```

---

## 🔍 Détails de fonctionnement & comportement

- **Parsing des arguments**
  - Le script découpe la saisie sur les **espaces** (`command.split()`).
  - Tout ce qui suit le nom de commande est pris comme **premier argument** (les noms contenant des espaces ne sont pas gérés).
  - Si aucun argument n’est fourni, l’option par défaut vaut `"."` (répertoire courant).

- **Encodage des fichiers**
  - Les fichiers créés par `mkfile` utilisent l’encodage **UTF-8**.

- **Gestion des erreurs**
  - Les exceptions sont capturées globalement et affichent :
    ```
    Erreur de syntaxe dans la commande - <commande>
    ```
  - Le message est générique et **n’indique pas la cause détaillée** (ex. permissions, chemin inexistant).

- **Boucle infinie**
  - Pas de commande **exit/quit**. Utilise `Ctrl+C` pour quitter.

---

## ⚠️ Limitations & points d’attention

1. **Noms avec espaces** non pris en charge (ex. `mkfile "Mon fichier.txt"` ne fonctionne pas).
2. **Pas de confirmation** pour les suppressions (`rm`, `rmdir`) → manipule avec prudence.
3. **`rmdir` ne supprime que les dossiers vides**. Pas d’effacement récursif.
4. **Pas de commande pour quitter** (nécessite `Ctrl+C`).
5. **Messages d’erreur peu explicites** (cause non affichée).
6. **Sécurité** : pas de sandboxing → fais attention aux chemins absolus et aux droits.
7. **Chemins relatifs/absolus** : la base est le **répertoire courant** (affecté par `cd`).

---

## 🛡️ Bonnes pratiques

- Teste d’abord dans un répertoire **temporaire** pour éviter les suppressions accidentelles.
- Utilise des **noms sans espaces** ou adapte le code pour gérer les guillemets.
- Vérifie les **permissions** (lecture/écriture) selon ton OS.
- Ajoute des **sauvegardes** avant les suppressions si nécessaire.

---

## 🚧 Idées d’amélioration

Voici quelques pistes pour rendre l’outil plus robuste et agréable :

1. **Ajout d’une commande de sortie**
   ```python
   if command in ("exit", "quit"):
       break
   ```
2. **Parsing avancé avec `shlex`** (support des guillemets et des espaces dans les chemins) :
   ```python
   import shlex
   parts = shlex.split(command_line)
   ```
3. **Messages d’erreur détaillés** :
   ```python
   except Exception as e:
       print(f"Erreur: {e}")
   ```
4. **Confirmation avant suppression** :
   ```python
   confirm = input(f"Supprimer {option} ? (o/N) ")
   if confirm.lower() == "o":
       os.remove(option)
   ```
5. **`rmdir` récursif** (avec prudence) :
   ```python
   import shutil
   shutil.rmtree(repertoire)
   ```
6. **Commande `pwd`** pour afficher le répertoire courant :
   ```python
   print(os.getcwd())
   ```
7. **Aide plus riche**, affichage tabulaire ou descriptions enrichies.
8. **Journalisation (`logging`)** des opérations pour audit.
9. **Validation des chemins** (existence, fichiers vs dossiers).
10. **Gestion des exceptions par commande** (au lieu du `try` global).

---

## 🧪 Tests simples à effectuer

- `mkdir demo` → `cd demo` → `mkfile a.txt` → `dir`
- `ren a.txt` → nouveau nom `b.txt` → `dir`
- `rm b.txt` → `cd ..` → `rmdir demo`
- `help` → vérifie l’affichage

---



## 🤝 Contribuer

- Ouvre une **issue** pour signaler un bug ou proposer une amélioration.
- Propose une **PR** si tu ajoutes des fonctionnalités (voir idées ci-dessus).
