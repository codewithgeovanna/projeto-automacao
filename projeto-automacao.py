# Passo a passo do projeto
# Passo 1: entrar no sistema da empresa

import pyautogui
import time

pyautogui.PAUSE = 1
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

# abrir o navegador
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
# entrar no link
pyautogui.write(link)
pyautogui.press("enter")
# fazer uma pausa maior para o site carregar
time.sleep(3)

# Passo 2: Fazer login
# selecionar o campo de email
pyautogui.click(x=1218, y=455)
# escrever o seu email
pyautogui.write("pythonimpressionador@gmail.com")
# passar para o próximo campo
pyautogui.press("tab")
pyautogui.write("sua senha muito muito muito dificilima")
# clique no botão de login
pyautogui.press("tab")
pyautogui.press("enter")
# fazer uma pausa maior para o site carregar
time.sleep(3)

# Passo 3: Abrir a base de dados (importar o arquivo)
import pandas

tabela = pandas.read_csv("produtos.csv")
print(tabela)

for linha in tabela.index:
# Passo 4: Cadastrar 1 produto
# clicar no campo do código do produto
  pyautogui.click(x=1011, y=326)
  codigo = (str(tabela.loc[linha, "codigo"]))
  pyautogui.write(codigo)
  # passar para o próximo campo
  pyautogui.press("tab")
  # marca
  marca = (str(tabela.loc[linha, "marca"]))
  pyautogui.write(marca)
  pyautogui.press("tab")
  # tipo
  tipo = (str(tabela.loc[linha, "tipo"]))
  pyautogui.write(tipo)
  pyautogui.press("tab")
  # categoria
  categoria = (str(tabela.loc[linha, "categoria"]))
  pyautogui.write(categoria)
  pyautogui.press("tab")
  # preco
  preco = (str(tabela.loc[linha, "preco_unitario"]))
  pyautogui.write(preco)
  pyautogui.press("tab")
  # custo
  custo = (str(tabela.loc[linha, "custo"]))
  pyautogui.write(custo)
  pyautogui.press("tab")
  # obs
  obs = (str(tabela.loc[linha, "obs"]))
  if obs != "nan":
    pyautogui.write(obs)
  # passar para o botao enviar
  pyautogui.press("tab")
  pyautogui.press("enter")
  pyautogui.scroll(5000)
# Passo 5: Repetir o passo 4 até acabar a lista de produtos
