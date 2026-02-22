# 🌐 Steiner Tree em Python

Implementação didática e experimental do **Problema da Árvore de Steiner** aplicada a grafos ponderados, com foco em fundamentos de teoria dos grafos, otimização combinatória e aplicações em Engenharia Elétrica e Computação.

Este projeto explora algoritmos aproximativos para construção de árvores de custo mínimo conectando um subconjunto específico de vértices (terminais), podendo incluir vértices adicionais (pontos de Steiner) para reduzir o custo total da rede.

---

## 📌 Sobre o Problema de Steiner

Dado:

* Um grafo ponderado ( G = (V, E) )
* Um subconjunto de vértices terminais ( T \subseteq V )

O objetivo é encontrar uma subárvore de custo mínimo que conecte todos os vértices de ( T ), permitindo a inclusão de vértices intermediários adicionais.

O problema é **NP-difícil**, sendo amplamente estudado em:

* 🛰️ Projeto de redes de telecomunicações
* ⚡ Sistemas de distribuição de energia
* 🖥️ Redes de computadores
* 🧠 Circuitos integrados (VLSI)

---

## 🏗️ Estrutura do Projeto

```
steiner/
│
├── main.py                # Arquivo principal
├── graph_utils.py         # Funções auxiliares para manipulação de grafos
├── steiner_algorithm.py   # Implementação do algoritmo de Steiner
├── examples/              # Exemplos de grafos de teste
└── README.md
```

---

## ⚙️ Tecnologias Utilizadas

* Python 3.x
* NetworkX
* Matplotlib (visualização opcional)

Instalação das dependências:

```bash
pip install networkx matplotlib
```

---

## ▶️ Como Executar

```bash
python main.py
```

O programa:

1. Cria ou carrega um grafo ponderado
2. Define o conjunto de vértices terminais
3. Executa o algoritmo aproximado de Steiner
4. Exibe:

   * A árvore resultante
   * O custo total
   * Visualização gráfica (opcional)

---

## 🧠 Abordagem Algorítmica

O projeto pode utilizar:

* Aproximação baseada em Árvore Geradora Mínima (MST)
* Fecho métrico dos terminais
* Algoritmos clássicos de grafos (Dijkstra, Kruskal, Prim)

Complexidade típica:

* Construção do fecho métrico:
  ( O(|T| \cdot (|E| + |V|\log|V|)) )
* MST sobre o fecho métrico:
  ( O(|E|\log|V|) )

---

## 📊 Exemplo Conceitual

Dado o grafo:

```
A ---2--- B
|         |
3         1
|         |
C ---4--- D
```

Terminais: {A, D}

A árvore de Steiner pode incluir vértices intermediários para reduzir o custo total da conexão.

---

## 🎓 Aplicações Acadêmicas

Este repositório pode ser utilizado em disciplinas como:

* Teoria dos Grafos
* Pesquisa Operacional
* Sistemas Inteligentes
* Engenharia de Redes
* Engenharia Elétrica (planejamento de redes)

---

## 🔬 Possíveis Extensões

* Implementação do algoritmo exato via Programação Inteira
* Comparação entre diferentes heurísticas
* Integração com algoritmos genéticos
* Análise estatística de desempenho
* Interface gráfica interativa

---

## 👨‍🏫 Autor

**Vitor Amadeu Souza**
Engenheiro de Computação
Professor e pesquisador nas áreas de grafos, sistemas inteligentes e engenharia elétrica.

---

## 📜 Licença

Este projeto é destinado a fins acadêmicos e educacionais.

