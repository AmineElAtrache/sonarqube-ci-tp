# SonarQube CI TP

Projet réalisé dans le cadre du **TP5 : Analyse de la qualité du code avec
SonarQube Cloud et GitHub Actions**.

**Auteur : Mohammed Amine El Atrach**

## Objectif

Mettre en place une chaîne d'intégration continue qui, à chaque push sur
`main` et à chaque Pull Request vers `main` :

1. installe Python 3.11 et les dépendances ;
2. exécute les tests unitaires avec Pytest ;
3. génère le rapport de couverture `coverage.xml` ;
4. lance l'analyse SonarQube Cloud ;
5. attend le verdict du Quality Gate (le job échoue s'il est refusé).

## Arborescence

```text
sonarqube-ci-tp/
├── src/
│   ├── __init__.py
│   ├── calculator.py
│   └── reporting.py
├── tests/
│   ├── test_calculator.py
│   └── test_reporting.py
├── requirements.txt
├── .gitignore
├── README.md
├── sonar-project.properties
└── .github/workflows/ci.yml
```

## Exécution locale

```bash
python -m pip install -r requirements.txt
python -m pytest -v
python -m pytest --cov=src --cov-branch --cov-report=term-missing --cov-report=xml:coverage.xml
```

## Qualité

- Analyse statique : SonarQube Cloud (méthode CI, analyse automatique désactivée).
- Le token SonarQube est stocké dans GitHub Secrets sous le nom `SONAR_TOKEN`
  et n'apparaît jamais dans le code.
- Quality Gate « Sonar way » appliqué au nouveau code.
