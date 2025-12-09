import pandas as pd
import os

#Carregar dados
df = pd.read_csv(os.path.join(os.path.dirname(__file__), 'Titanic-Dataset.csv'))
print("Dimensões originais:", df.shape)

#Análise Exploratória Inicial
print("\nPrimeiras 5 linhas:")
print(df.head())

print("\nEstatísticas descritivas:")
print(df.describe())

print("\nInformações sobre tipos de dados e valores nulos:")
print(df.info())

# Tratamento de Valores Ausentes
print("\nValores nulos antes do tratamento:")
print(df.isnull().sum())

#Age: Preencher com mediana, pois é robusta a outliers
df['Age'] = df['Age'].fillna(df['Age'].median())

#Cabin: Preencher com 'Unknown' devido à alta cardinalidade e muitos nulos
df['Cabin'] = df['Cabin'].fillna('Unknown')

#Embarked: Preencher com a moda
df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])

print("\nValores nulos após tratamento:")
print(df.isnull().sum())

#Feature Engineering
#Criar FamilySize
df['FamilySize'] = df['SibSp'] + df['Parch'] + 1

#Extrair títulos de Name
df['Title'] = df['Name'].str.extract(' ([A-Za-z]+)\.', expand=False)

#Agrupar títulos raros
title_mapping = {
    "Mr": "Mr",
    "Mrs": "Mrs",
    "Miss": "Miss",
    "Master": "Master",
    "Dr": "Officer",
    "Rev": "Officer",
    "Col": "Officer",
    "Major": "Officer",
    "Mlle": "Miss",
    "Countess": "Royalty",
    "Ms": "Mrs",
    "Lady": "Royalty",
    "Jonkheer": "Royalty",
    "Don": "Royalty",
    "Dona": "Royalty",
    "Mme": "Mrs",
    "Capt": "Officer",
    "Sir": "Royalty"
}
df['Title'] = df['Title'].map(title_mapping).fillna('Rare')


#Tratamento de Duplicatas e Outliers
#Remover duplicatas
initial_shape = df.shape
df.drop_duplicates(inplace=True)
print(f"\nDuplicatas removidas: {initial_shape[0] - df.shape[0]}")


#Limpeza de Colunas Irrelevantes
#Remover Ticket, Name
df.drop(['Ticket', 'Name'], axis=1, inplace=True)

#Exportação do Dataset Limpo
df.to_csv('titanic_cleaned.csv', index=False)

print("\nDimensões finais:", df.shape)
print("\nColunas restantes:")
print(df.columns.tolist())

# Resumo final
print("\n--- RESUMO FINAL ---")
print(f"Dimensões antes: {initial_shape}")
print(f"Dimensões depois: {df.shape}")
print("Colunas alteradas/removidas:")
print("- Age: Preenchido com mediana")
print("- Cabin: Preenchido com 'Unknown'")
print("- Embarked: Preenchido com moda")
print("- Title: Extraído de Name")
print("- FamilySize: Criado a partir de SibSp + Parch + 1")
print("- PassengerId, Ticket, Name: Removidos")
print("Estratégias para valores nulos:")
print("- Age: Mediana (robusta a outliers)")
print("- Cabin: 'Unknown' (alta cardinalidade)")
print("- Embarked: Moda (valor mais frequente)")