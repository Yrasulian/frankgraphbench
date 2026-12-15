# Daten anschauen: NatUKE-Splits mit pandas lesen und zaehlen.
# Ausfuehren: in VS Code mit F5, oder im Terminal: python daten_anschauen.py

import os
import pandas as pd

ORDNER = r"D:\HTWK\Masterarbeit\quellen\natuke-data\splits"
os.chdir(ORDNER)   # ab hier werden die CSVs in diesem Ordner gesucht

# 1) Eine Datei laden und die ersten Zeilen ansehen
train = pd.read_csv("train_doi_bioActivity_0_1st.csv")
test = pd.read_csv("test_doi_bioActivity_0_1st.csv")
print(train.head())          # erste 5 Zeilen
print(train.shape)           # (Zeilen, Spalten)

# 2) train und test zusammenfuegen = alle Kanten dieser Eigenschaft
alle = pd.concat([train, test])
print("Kanten:", len(alle))
print("Paper:", alle["node"].nunique())
print("verschiedene Werte:", alle["neighbor"].nunique())

# 3) Haeufigste Werte
print(alle["neighbor"].value_counts().head(10))

# 4) Wie viele Werte hat ein Paper?
pro_paper = alle.groupby("node")["neighbor"].nunique()
print(pro_paper.value_counts().sort_index())   # 1 Wert: x Paper, 2 Werte: y Paper ...

# 5) Welche Paper stehen in train UND test?
beide = set(train["node"]) & set(test["node"])
print("Paper in train und test:", len(beide))
