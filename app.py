from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
from time import sleep

# Lê a base de dados
tabela = pd.read_csv('produtos.csv')

# Inicia o navegador
driver = webdriver.Edge()  # ou webdriver.Chrome() se preferir
driver.get('https://dlp.hashtagtreinamentos.com/python/intensivao/login')
driver.maximize_window()
sleep(1)

# Login
driver.find_element(By.ID, 'email').send_keys('meuemail@gmail.com')
sleep(0.5)
driver.find_element(By.ID, 'password').send_keys('123456')
sleep(0.5)
driver.find_element(By.ID, 'pgtpy-botao').click()
sleep(1)

for linha in tabela.index:
    # Exemplo de preenchimento dos campos (ajuste os seletores conforme o site)
    driver.find_element(By.ID, 'codigo').send_keys(str(tabela.loc[linha, 'codigo']))
    sleep(0.5)
    driver.find_element(By.ID, 'marca').send_keys(str(tabela.loc[linha, 'marca']))
    sleep(0.5)
    driver.find_element(By.ID, 'tipo').send_keys(str(tabela.loc[linha, 'tipo']))
    sleep(0.5)
    driver.find_element(By.ID, 'categoria').send_keys(str(tabela.loc[linha, 'categoria']))
    sleep(0.5)
    driver.find_element(By.ID, 'preco_unitario').send_keys(str(tabela.loc[linha, 'preco_unitario']))
    sleep(0.5)
    driver.find_element(By.ID, 'custo').send_keys(str(tabela.loc[linha, 'custo']))
    sleep(0.5)
    obs = str(tabela.loc[linha, 'obs'])
    if obs != 'nan':
        driver.find_element(By.ID, 'obs').send_keys(obs)
        sleep(0.5)
    # Envia o formulário (ajuste o seletor do botão conforme necessário)
    driver.find_element(By.ID, 'pgtpy-botao').click()
    sleep(1)

driver.quit()
