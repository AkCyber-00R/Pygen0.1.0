````markdown

# Pygen

Pygen est un outil en ligne de commande permettant de générer rapidement une structure de projet Python propre et organisée.

---


````

---

---

## Installer

```bash
cd Pygen
pip install -e .
````
---

## Version

```bash
Pygen --version
````

## Desinstaller

```bash
pip uninstall pygen
````

---

## Utilisation

```bash
pygen create <projectname> --path <location>
```

### Exemple

```bash
pygen create TestProject --path D:\Projects
```

---

## Résultat généré

* App/

  * core/
  * models/
  * controllers/
  * services/
  * views/
  * utils/
* tests/
* docs/
* assets/
* data/
* main.py
* README.md
* requirements.txt
* .gitignore

---

## ⚙️ Description

Pygen automatise la création d’une base de projet Python standard afin de gagner du temps et d’assurer une structure propre dès le départ.

```
```
