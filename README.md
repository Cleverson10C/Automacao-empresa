# ⚙️ Automação de Cadastro de Produtos

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-267B35?style=for-the-badge&logo=selenium&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)

## 📋 Sobre o projeto

A **Automação de Cadastro de Produtos** demonstra como preencher repetidamente um formulário web a partir de uma base de produtos. O projeto usa um ambiente didático de cadastro.

### Como funciona na prática

1. Prepare o CSV com código, marca, tipo, categoria, preço unitário, custo e observações.
2. O script abre o navegador, passa pela tela de login do ambiente de exemplo e envia o formulário uma vez por produto. O campo de observações só recebe valor quando está preenchido na base.

### Como o projeto é construído

O pandas lê o CSV e o Selenium interage com o navegador. Ao trocar de sistema, revise a URL e os seletores dos campos.

## ✨ Funcionalidades

- Lê os dados de `produtos.csv` com pandas.
- Abre o sistema em um navegador e preenche os campos do formulário para cada produto.
- Preenche o campo de observações quando o registro contém um valor.

## 🗂️ Estrutura do projeto

```text
Automacao-empresa/
├── app.py        # Lê a base de produtos e preenche o formulário web com Selenium
├── produtos.csv  # Base de entrada com código, marca, tipo, categoria, preço unitário, custo e observações
├── posicoes.py   # Script auxiliar para identificar posições na tela
└── README.md     # Documentação do projeto
```

## 📦 Requisitos

- Python 3.7 ou superior.
- Microsoft Edge, usado no script. Para usar Chrome, ajuste a inicialização do navegador.
- WebDriver compatível com o navegador, caso a instalação do Selenium exija configuração manual.

## 🚀 Como executar

1. Coloque `produtos.csv` no mesmo diretório de `app.py`.
2. Instale as dependências.

   ```bash
   python -m pip install selenium pandas
   ```

3. Revise a URL, os dados de login de exemplo e os seletores do formulário no script.
4. Execute o cadastro.

   ```bash
   python app.py
   ```

## Como adaptar

A URL presente no script aponta para um ambiente didático. Para outro formulário, ajuste os seletores `By.ID` ou `By.NAME` e confira os nomes das colunas do CSV.

## 👨‍💻 Desenvolvedor

**Cleverson dos Passos**

[![GitHub](https://img.shields.io/badge/GitHub-Cleverson10C-24292F?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Cleverson10C)
[![Portfólio](https://img.shields.io/badge/Portf%C3%B3lio-www.cleversondev.com.br-0F766E?style=for-the-badge)](https://www.cleversondev.com.br/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Cleverson%20dos%20Passos-0A66C2?style=for-the-badge)](https://www.linkedin.com/in/cleverson-dos-passos/)
