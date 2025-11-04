# 📦 Sistema de Controle de Estoque

## 🧾 Descrição do Projeto

O **Sistema de Controle de Estoque** é uma aplicação interativa desenvolvida em **Python** utilizando o **Streamlit**, que permite o **gerenciamento e visualização de produtos em estoque** de forma prática e intuitiva.  

O sistema possibilita:
- Adicionar novos produtos ao estoque;  
- Filtrar produtos por categoria;  
- Visualizar métricas e gráficos de desempenho;  
- Exportar os dados para CSV;  
- Carregar automaticamente os produtos salvos no arquivo `estoque.csv`.  

Este projeto foi desenvolvido com foco em usabilidade, visualização de dados e manipulação simples de informações.

---

## ⚙️ Tecnologias Utilizadas

| Tecnologia | Função |
|-------------|--------|
| **Python 3.10+** | Linguagem principal do projeto |
| **Streamlit** | Framework para criação de dashboards e interfaces web interativas |
| **Pandas** | Manipulação e armazenamento de dados em formato tabular |
| **Plotly Express** | Geração de gráficos dinâmicos e interativos |
| **CSV** | Formato de persistência dos dados do estoque |

---

## 🧩 Estrutura do Projeto

```
📁 Projeto_Estoque/
│
├── estoque.csv           # Arquivo com os dados iniciais do estoque
├── app.py                # Código principal do projeto Streamlit
└── README.md             # Documentação técnica e instruções
```

---

## 🚀 Instalação e Configuração

### ✅ 1. Pré-requisitos

Antes de começar, certifique-se de ter instalado em sua máquina:

- **Python 3.10 ou superior**
- **pip** (gerenciador de pacotes do Python)

Verifique as versões instaladas com:
```bash
python --version
pip --version
```

---

### ⚙️ 2. Criar e ativar um ambiente virtual (opcional, mas recomendado)

```bash
# Criar ambiente virtual
python -m venv venv

# Ativar ambiente (Windows)
venv\Scripts\activate

# Ativar ambiente (Linux / macOS)
source venv/bin/activate
```

---

### 📦 3. Instalar dependências

Execute o comando abaixo para instalar as bibliotecas necessárias:

```bash
pip install streamlit pandas plotly
```

---

### 📁 4. Estrutura de arquivos esperada

Coloque o arquivo `estoque.csv` e o código `app.py` na **mesma pasta**.  
Certifique-se de que o `estoque.csv` contenha o seguinte conteúdo inicial:

```csv
Produto,Categoria,Quantidade,Preço,Estoque Mínimo
Mouse Gamer,Periféricos,25,120.00,10
Teclado Mecânico,Periféricos,15,250.00,5
Monitor 24'',Monitores,10,900.00,3
Cadeira Gamer,Móveis,5,1100.00,2
Headset,Áudio,20,180.00,5
```

---

### ▶️ 5. Executar o projeto

No terminal, dentro da pasta do projeto, execute:

```bash
streamlit run app.py
```

O Streamlit abrirá automaticamente o dashboard no navegador padrão.  
Caso isso não ocorra, acesse manualmente o link exibido no terminal, como:
```
Local URL: http://localhost:8501
```

---

## 🧠 Como Usar o Sistema

1. **Adicionar Produtos:**  
   - No menu lateral, preencha as informações do produto (nome, categoria, quantidade, preço e estoque mínimo).  
   - Clique em **“Adicionar”**.  
   - O produto será salvo automaticamente no arquivo `estoque.csv`.

2. **Filtrar Produtos:**  
   - Use o seletor “Categoria” no menu lateral para visualizar apenas os produtos desejados.  

3. **Visualizar Dados:**  
   - A tabela principal mostra os produtos cadastrados.  
   - Os indicadores acima informam o total de produtos, quantidade total e valor total em estoque.  
   - O gráfico “📊 Estoque Atual vs Estoque Mínimo” mostra a comparação visual de cada item.  

4. **Exportar Dados:**  
   - Clique em **“Exportar para CSV”** no menu lateral para salvar as alterações no arquivo `estoque.csv`.

---

## 📈 Exemplo de Saída

O dashboard exibe:

- Tabela com todos os produtos cadastrados  
- Indicadores numéricos:
  - Total de produtos  
  - Itens em estoque  
  - Valor total em estoque  
- Gráfico comparativo de quantidade atual x estoque mínimo  

---

## 💡 Possíveis Melhorias Futuras

- Importar produtos de um arquivo CSV diretamente pela interface  
- Controle de usuários e autenticação  
- Geração de relatórios em PDF  
- Notificações automáticas para produtos abaixo do estoque mínimo  

---

## 👨‍💻 Autor

**Joás Gomes**  
Estudante de **Ciência da Computação** — Universidade Federal Rural de Pernambuco (UFRPE)
