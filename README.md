# 💧 Controle de Nível de Água

Sistema simples desenvolvido em Python para simular o monitoramento de um reservatório de água, exibindo alertas coloridos no terminal conforme o nível detectado.

---

## 📌 Sobre o Projeto

Este projeto foi criado com o objetivo de aplicar conceitos fundamentais de programação, como:

* Estruturas condicionais
* Funções
* Listas
* Uso de bibliotecas externas

A aplicação simula diferentes níveis de água e apresenta mensagens com cores específicas para facilitar a visualização do estado do reservatório.

---

## 🚦 Níveis do Sistema

| Nível | Situação              | Cor no Terminal |
| ----- | --------------------- | --------------- |
| 1     | Muito baixo (crítico) | Vermelho        |
| 2     | Baixo (atenção)       | Amarelo         |
| 3     | Médio (estável)       | Verde           |
| 4     | Alto (atenção)        | Ciano           |
| 5     | Muito alto (alerta)   | Azul            |

---

## 🛠️ Tecnologias Utilizadas

* Python
* Biblioteca `colorama`

---

## ▶️ Como Executar

### 1. Instalar dependência

```bash
pip install colorama
```

### 2. Executar o programa

```bash
python main.py
```

---

## 📂 Estrutura do Projeto

```
controle-nivel-agua/
├── main.py
└── README.md
```

---

## 💡 Exemplo de Saída

O sistema exibirá mensagens como:

```
Nível 1: Muito baixo - crítico
Nível 2: Baixo - atenção
Nível 3: Médio - estável
Nível 4: Alto - atenção
Nível 5: Muito alto - alerta
```

Cada mensagem aparecerá com uma cor diferente no terminal.

---

## 🎯 Objetivo Acadêmico

Projeto desenvolvido como atividade prática para reforçar conceitos de lógica de programação e simulação de sistemas reais.

---

## 👨‍💻 Autor

Jonathan Gonçalves

---

## 📄 Licença

Este projeto é para fins educacionais.
