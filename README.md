# 🔍 Busca Acessível — Motor de Busca para Idosos

![Python](https://img.shields.io/badge/Python-3.13%2B-blue)
![Django](https://img.shields.io/badge/Django-5.0-green)
![dotenv](https://img.shields.io/badge/Env-Seguro-yellow)
![Acessibilidade](https://img.shields.io/badge/Acessibilidade-♿-purple)

Este projeto foi desenvolvido como parte de um trabalho acadêmico com o objetivo de criar um **motor de buscas acessível**, voltado especialmente para **pessoas idosas**.  
A aplicação é simples, leve e funcional, permitindo que o usuário busque **produtos reais do site OLX** por meio da **API do SerpApi (Google Search)**, exibindo resultados de forma amigável e visualmente acessível.

---

## 🧠 Objetivo

Facilitar o uso da tecnologia por pessoas idosas, oferecendo uma interface limpa, intuitiva e de fácil leitura.  
A ideia é ajudar quem não tem familiaridade com buscas complexas a **encontrar produtos de forma direta** e sem distrações.

---

## 🏗️ Tecnologias Utilizadas

- **Python 3.13+**
- **Django 5**
- **Requests**
- **python-dotenv**
- **HTML e CSS com foco em acessibilidade (alto contraste, fontes ampliadas, navegação simples)**

---

## ⚙️ Instalação e Configuração

1. **Clone este repositório:**
   ```bash
   git clone https://github.com/Iorran-S/busca_acessivel.git
   cd busca_acessivel
   ```

2. **Instale as dependências:**
   ```bash
   pip install django requests python-dotenv
   ```

3. **Crie um arquivo `.env` na raiz do projeto (mesmo nível do `manage.py`) com o conteúdo:**
   ```bash
   SERPAPI_KEY=coloque_sua_api_key_aqui
   ```

4. **Atenção:**  
   É necessário criar uma conta gratuita em [https://serpapi.com/dashboard](https://serpapi.com/dashboard) para obter sua chave de API.

5. **Execute o servidor:**
   ```bash
   python manage.py runserver
   ```

6. **Acesse no navegador:**
   ```
   http://127.0.0.1:8000/
   ```

---

## 🔐 Segurança

O arquivo `.env` está incluído no `.gitignore` para garantir que a chave da API **não seja enviada ao GitHub**.  
Certifique-se de manter suas credenciais protegidas e **nunca compartilhá-las publicamente**.

---

## 👵 Acessibilidade

Este projeto segue boas práticas de acessibilidade:

- Tipografia grande e legível  
- Contraste de cores otimizado  
- Layout simplificado, sem elementos distrativos  
- Textos explicativos para orientar o usuário  
- Compatibilidade com leitores de tela  

---

## 💡 Futuras Melhorias

- Inclusão de suporte por voz (busca falada)  
- Filtros de categoria e localização  
- Interface responsiva para tablets e celulares  
- Suporte a modo escuro  

---

## 👤 Autor

**Iorran Araújo**  
Estudante de Ciência de Dados | Desenvolvedor em formação  
[LinkedIn](https://www.linkedin.com/feed/?trk=guest_homepage-basic_nav-header-signin)

---

## 🧩 Licença

Este projeto é de uso livre para fins educacionais.
