# Automação Empresa



> Projeto para automação de cadastro de produtos em sistema web utilizando Python e Selenium.


# Estrutura

- `app.py`: Script principal que lê a base de dados `produtos.csv` e preenche os campos do site via Selenium.

- `produtos.csv`: Base de dados dos produtos, com as colunas: `codigo`, `marca`, `tipo`, `categoria`, `preco_unitario`, `custo`, `obs`.- `produtos.csv`: Base de dados dos produtos.

# Como executar

1. Instale as dependências

   ```pwsh1. Instale as dependências:

   pip install selenium pandas   

   ```   pip install pandas

2. Baixe o WebDriver do navegador Edge ou Chrome e coloque o executável no PATH.   ```

3. Execute o script principal

   ```pwsh   ```

   python app.py   python app.py

   ```   ```

# Exemplo de código

```python## Como adaptar para Selenium

from selenium import webdriver. Instale o Selenium:

from selenium.webdriver.common.by import By  

import pandas as pd   pip install selenium pandas

from time import sleep   

2. Baixe o WebDriver do navegador desejado (Edge ou Chrome).

tabela = pd.read_csv('produtos.csv')3. Adapte o script para usar seletores do Selenium conforme os campos do site.

driver = webdriver.Edge()

driver.get('https://dlp.hashtagtreinamentos.com/python/intensivao/login')Requisitos

driver.maximize_window()- Python 3.7+

sleep(1)- Windows

# Login- Navegador Edge ou Chrome


for linha in tabela.index: Observações

    driver.find_element(By.ID, 'pgtpy-botao').click()- Para automação com Selenium, ajuste os seletores conforme o site.

    # ...demais campos...- O arquivo `produtos.csv` deve estar no mesmo diretório do script.

    sleep(1)

driver.quit() 

## Requisitos---

- Python 3.7+Dúvidas ou sugestões? Contribua!

- Windows
- Navegador Edge ou Chrome
- WebDriver compatível

## Observações
- Ajuste os seletores (`By.ID`, `By.NAME`) conforme o site.
- O arquivo `produtos.csv` deve estar no mesmo diretório do script.
- O campo `obs` é opcional.

## Autor
Cleverson10C

---
Dúvidas ou sugestões? Contribua!

    




