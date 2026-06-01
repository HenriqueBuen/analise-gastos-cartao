# 💳 Análise de Gastos com Cartão de Crédito

> Projeto de análise exploratória para entender padrões de consumo e identificar oportunidades de controle financeiro pessoal.

---

## 📌 Por que esse projeto?

Dados de transações de cartão de crédito estão entre os mais ricos para análise de comportamento financeiro. Resolvi explorar esse cenário com dados simulados para praticar análise exploratória e responder perguntas reais de negócio:

- **Em quais categorias as pessoas mais gastam?**
- **Quais dias e horários concentram mais transações?**
- **Existem gastos fora do padrão?**
- **Como visualizar essas informações de forma clara?**

---

## 🗂️ Estrutura do Projeto

```
analise-gastos-cartao/
│
├── analise_gastos.py     # Análise exploratória principal
├── consultas_gastos.sql  # Perguntas respondidas com SQL
└── README.md
```

---

## 🛠️ Ferramentas usadas

| Ferramenta | Por quê usei |
|---|---|
| **Python + pandas** | Manipulação e limpeza dos dados |
| **matplotlib + seaborn** | Visualizações dos padrões de consumo |
| **SQL (PostgreSQL)** | Consultas analíticas por categoria e período |

---

## 📊 Sobre os Dados

Dataset simulado com **5.000 transações** de cartão de crédito ao longo de 12 meses, contendo:

| Coluna | Descrição |
|---|---|
| `transacao_id` | Identificador único da transação |
| `data` | Data e hora da transação |
| `categoria` | Tipo de gasto (alimentação, transporte, lazer…) |
| `estabelecimento` | Nome do estabelecimento |
| `valor` | Valor em R$ |
| `parcelado` | Transação foi parcelada? (Sim/Não) |
| `cidade` | Cidade onde ocorreu a compra |

---

## 💡 O que eu descobri

### 📌 Alimentação e Transporte respondem por mais da metade dos gastos
As duas categorias juntas concentram ~55% do total gasto. São gastos recorrentes e difíceis de cortar — e também os mais previsíveis para estratégias de cashback e benefícios personalizados.

### 📌 Sextas e sábados concentram 40% das transações de lazer
Os gastos com lazer disparam no fim de semana. Esse padrão abre espaço para benefícios segmentados por dia da semana.

### 📌 Transações parceladas têm ticket médio 4x maior
O parcelamento está sendo usado para compras planejadas e de maior valor — não necessariamente como sinal de endividamento.

### 📌 Gastos fora do padrão detectados via z-score
Identifiquei transações com valores muito acima da média usando z-score — base para sistemas de alerta automático.

---

## 🔍 O que o SQL responde

- Visão geral do período (total, ticket médio, datas)
- Gastos por categoria com participação percentual
- Comparativo parcelado vs à vista
- Gastos por dia da semana e por horário
- Evolução mensal com variação vs mês anterior
- Top 10 estabelecimentos por valor gasto
- Transações fora do padrão (z-score > 2.5)
- Lazer: fim de semana vs dias úteis

---

## ✅ O que eu aprenderia em produção

- Trabalhar com dados reais de transações em maior volume
- Criar pipelines de transformação mais robustos
- Construir dashboards para visualização pelo usuário final
- Aplicar modelos de detecção de anomalia mais sofisticados

---

## ▶️ Como rodar

```bash
pip install pandas matplotlib seaborn

python analise_gastos.py
```

---

## 👤 Sobre mim

Estou em formação na área de dados e esse projeto nasceu da vontade de entender como dados de transações podem gerar valor real. Toda sugestão é bem-vinda!

**[LinkedIn](https://linkedin.com/in/seu-perfil) · [GitHub](https://github.com/seu-usuario)**

---

*Dataset 100% simulado. Nenhum dado real foi utilizado.*
