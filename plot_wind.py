import pandas as pd
import matplotlib.pyplot as plt

def load_data(file_path):
    """
    Carrega uma tabela delimitada por TAB,
    ignorando as duas primeiras linhas de metadados.
    """
    df = pd.read_csv(
        file_path,
        delimiter="\t",
        skiprows=2,
        header=None
    )
    
    # Define nomes de colunas simples e genéricos
    df.columns = ["Time"] + [f"Var_{i}" for i in range(1, len(df.columns))]
    
    return df


# Exemplo: carregar um arquivo (troque "dados.txt" pelo seu arquivo real)
data = load_data("dados.txt")


# ==========================
#  Conversão simples de tempo
# ==========================

# Converte Time para número
data["Time"] = pd.to_numeric(data["Time"], errors="coerce")

# Converte em datas a partir de um ano base (exemplo genérico)
ano_base = "2023"
data["Time"] = pd.to_datetime(ano_base, format="%Y") + pd.to_timedelta(data["Time"] - 1, unit="D")


# ==========================
#    Estatística simples
# ==========================

# Cálculo de média, máximo e mínimo de Var_1 (exemplo)
media_var1 = data["Var_1"].mean()
max_var1 = data["Var_1"].max()
min_var1 = data["Var_1"].min()

print("Estatísticas de Var_1:")
print(f"  Média : {media_var1:.2f}")
print(f"  Máximo: {max_var1:.2f}")
print(f"  Mínimo: {min_var1:.2f}")


# ==========================
#       Plot simples
# ==========================

plt.figure(figsize=(10, 5))
plt.plot(data["Time"], data["Var_1"], label="Var_1", linewidth=1.2)

plt.title("Exemplo de Série Temporal (Var_1)")
plt.xlabel("Tempo")
plt.ylabel("Valor")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

