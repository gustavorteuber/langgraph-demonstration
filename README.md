# 🤖 LangGraph Multi-Agentes - Supervisor vs Swarm

Projeto demonstrativo com agentes LangGraph implementando dois padrões arquiteturais distintos de multi-agentes com tracing completo no LangSmith.

## 📋 Visão Geral

Este projeto demonstra **duas arquiteturas fundamentais** para sistemas multi-agentes:

## 🎯 **Padrão Supervisor (Hierárquico)**

### Como Funciona:
```
Supervisor (Coordenador Central)
    ↓
Pesquisador (Worker Especializado)
    ↓
Analista (Worker Especializado)
```

### Características:
- **🏢 Hierarquia**: Um agente central coordena todos os outros
- **📋 Controle centralizado**: O supervisor decide quem faz o quê
- **🔄 Sequencial**: Execução em ordem específica
- **🎯 Especialização**: Cada worker tem uma função bem definida
- **⚖️ Balanceamento**: Distribuição inteligente de tarefas

### Quando Usar:
- ✅ Tarefas que precisam de ordem específica
- ✅ Quando há dependências entre etapas
- ✅ Controle fino sobre o fluxo de trabalho
- ✅ Cenários que exigem validação/aprovação central

### Exemplo Real:
"Análise de mercado" → Supervisor decide: primeiro pesquisa dados, depois analisa resultados.

---

## 🔄 **Padrão Swarm (Distribuído)**

### Como Funciona:
```
Distribuidor → Worker-1 → Worker-2 → Worker-3 → Coordenador
               (Paralelo)  (Paralelo)  (Paralelo)
```

### Características:
- **🌐 Distribuição**: Múltiplos agentes trabalhando simultaneamente
- **⚡ Paralelismo**: Execução simultânea de tarefas independentes
- **🤝 Colaboração**: Workers compartilham resultados
- **📈 Escalabilidade**: Fácil adicionar novos workers
- **🔧 Flexibilidade**: Cada worker pode usar ferramentas diferentes

### Quando Usar:
- ✅ Tarefas que podem ser feitas em paralelo
- ✅ Alto volume de trabalho para distribuir
- ✅ Quando velocidade é prioridade
- ✅ Cenários que precisam de diferentes especialistas

### Exemplo Real:
"Criar campanha de marketing" → Worker-1 analisa mercado, Worker-2 cria conteúdo, Worker-3 revisa técnicas, todos ao mesmo tempo.

---

## 🔍 **Comparação Detalhada**

| Aspecto | 🎯 Supervisor | 🔄 Swarm |
|---------|---------------|-----------|
| **Coordenação** | Centralizada | Distribuída |
| **Execução** | Sequencial | Paralela |
| **Controle** | Rígido | Flexível |
| **Velocidade** | Moderada | Alta |
| **Complexidade** | Baixa | Média |
| **Escalabilidade** | Limitada | Alta |
| **Dependências** | Suporta bem | Limitada |
| **Debug** | Fácil | Complexo |

### 🎯 **Supervisor é melhor para:**
- Workflows com etapas dependentes
- Processos que precisam de validação
- Tarefas que exigem ordem específica
- Controle fino sobre o resultado

### 🔄 **Swarm é melhor para:**
- Processamento de alto volume
- Tarefas independentes entre si
- Quando velocidade é prioridade
- Sistemas que precisam escalar

---

## 🚀 **Implementação Neste Projeto**

### 🎯 **Agente Supervisor Nativo**
Usa a biblioteca oficial `langgraph-supervisor` com recursos avançados:

#### ✨ **Recursos da Biblioteca Nativa**
- **🔧 Tools integradas**: Agentes com ferramentas especializadas
- **🤖 React Agents**: Padrão oficial do LangGraph  
- **🔄 Handoff automático**: Transferência inteligente entre agentes
- **📊 Rastreamento completo**: Histórico detalhado de execução
- **⚡ Performance otimizada**: Biblioteca mantida pela LangChain
- **🛠️ Zero configuração**: Setup automático de comunicação

#### 🎯 **Agentes Especializados**
1. **Pesquisador de Mercado**: Tool para pesquisa de dados, tendências e concorrência
2. **Analista Estratégico**: Tool para análise de dados e geração de insights

**Fluxo**: Supervisor coordena → Pesquisador usa tool de pesquisa → Analista usa tool de análise → Resultado consolidado

### 🔄 **Agente Swarm**
1. **Distribuidor**: Define 3 tarefas paralelas
2. **Worker-1**: Análise de mercado (especialista em tendências)
3. **Worker-2**: Criação de conteúdo (especialista em marketing)
4. **Worker-3**: Revisão técnica (especialista em implementação)
5. **Coordenador**: Consolida todos os resultados

**Exemplo de fluxo**: "Lançar produto" → Distribuidor define tarefas → Todos workers executam simultaneamente → Coordenador une os resultados.

---

## 🚀 Como Usar

### 1. **Interface de Chat Interativa**
```bash
python3 interface_chat.py
```

**Funcionalidades:**
- Chat direto com os agentes
- Respostas categorizadas (supervisor, pesquisador, analista, etc.)
- Interface amigável em português
- Tracing automático no LangSmith

### 2. **LangGraph Studio (Interface Visual)**

**Pré-requisitos:**
- Python 3.12+ (obrigatório para o dev server)
- Virtual environment recomendado

**Configuração:**
```bash
# Instalar Python 3.12
brew install python@3.12

# Criar ambiente virtual
/opt/homebrew/bin/python3.12 -m venv venv_langgraph
source venv_langgraph/bin/activate

# Instalar dependências
pip install -r requirements.txt
```

**Executar o Studio:**
```bash
source venv_langgraph/bin/activate
langgraph dev
```

**URLs disponíveis:**
- 🎨 **Studio UI**: https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024
- 🚀 **API Local**: http://127.0.0.1:2024
- 📚 **Documentação**: http://127.0.0.1:2024/docs

## 🏗️ Estrutura do Projeto

```
lanngraph-sepe/
├── 📁 Configuração
│   ├── langgraph.json          # Configuração dos grafos
│   ├── .env                    # API keys e configurações
│   └── requirements.txt        # Dependências Python
│
├── 🤖 Agentes Principais
│   ├── agente_supervisor.py    # Supervisor nativo (biblioteca oficial)
│   └── agente_swarm.py         # Padrão Swarm (distribuído)
│
├── 🧪 Testes e Interfaces
│   ├── interface_chat.py       # Interface de chat interativa
│   └── teste_agentes.py        # Testes automatizados
│
├── 🔧 Ambiente Virtual
│   └── venv_langgraph/         # Python 3.12 + LangGraph CLI
│
└── 📖 Documentação
    └── README.md               # Este arquivo
```

## 🔍 Fluxos dos Agentes

### Supervisor Agent
```mermaid
graph TD
    A[START] --> B[Supervisor]
    B --> C[Pesquisador]
    C --> D[Analista]
    D --> E[END]
```

**Fluxo:**
1. **Supervisor**: Coordena e decide qual agente chamar
2. **Pesquisador**: Usa tool de pesquisa para coletar dados
3. **Analista**: Usa tool de análise para gerar insights
4. **Handoff automático**: Transferência inteligente entre agentes

### Swarm Agent
```mermaid
graph TD
    A[START] --> B[Distribuidor]
    B --> C[Trabalhador-1<br/>Análise Mercado]
    C --> D[Trabalhador-2<br/>Criação Conteúdo]
    D --> E[Trabalhador-3<br/>Revisão Técnica]
    E --> F[Coordenador]
    F --> G[END]
```

**Fluxo:**
1. **Distribuidor**: Define e distribui tarefas
2. **Trabalhador-1**: Especialista em análise de mercado
3. **Trabalhador-2**: Especialista em criação de conteúdo
4. **Trabalhador-3**: Especialista em revisão técnica
5. **Coordenador**: Consolida resultados finais

## 📊 Tracing no LangSmith

### Configuração Automática
- **Projeto**: `pr-best-competitor-59`
- **Endpoint**: https://api.smith.langchain.com
- **Tracing**: Ativo para todas as execuções

### Visualizar Traces
1. Acesse: https://smith.langchain.com/
2. Navegue para o projeto `pr-best-competitor-59`
3. Veja execuções em tempo real dos agentes

**O que você verá:**
- 🔍 **Fluxo completo**: Cada etapa do agente
- ⏱️ **Tempo de execução**: Latência de cada nó
- 💬 **Mensagens**: Entradas e saídas completas
- 🧠 **Tokens**: Uso da API OpenAI
- ❌ **Erros**: Debug detalhado quando necessário

## ⚙️ Configuração

### 1. **Variáveis de Ambiente (.env)**
```bash
# LangSmith Configuration
LANGSMITH_TRACING=true
LANGSMITH_ENDPOINT=https://api.smith.langchain.com
LANGSMITH_API_KEY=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
LANGSMITH_PROJECT=pr-best-competitor-59

```

### 2. **Configuração do LangGraph (langgraph.json)**
```json
{
  "dependencies": ["."],
  "graphs": {
    "supervisor": "./agente_supervisor.py:graph",
    "swarm": "./agente_swarm.py:graph"
  },
  "env": ".env"
}
```

## 🧪 Exemplos de Uso

### Chat Interface
```bash
$ python3 interface_chat.py

🚀 Interface de Chat - LangGraph Agents
==================================================

Escolha uma opção:
1. Chat com Supervisor Agent
2. Chat com Swarm Agent
3. Sair

Sua escolha (1-3): 1

🤖 Chat com Supervisor Agent
Digite 'sair' para voltar ao menu principal

Você: Preciso de uma análise de mercado para produtos de IA

# [
#   {"message": "Preciso de uma análise de mercado para produtos de IA"}
# ]

🔄 Processando com Supervisor Agent...

📋 Resposta do Supervisor:
🎯 Supervisor: Coordenando análise de mercado para IA...
🔍 Pesquisador: [Tool] Pesquisou dados sobre mercado de IA...
📊 Analista: [Tool] Analisou dados e gerou insights estratégicos...
```

### Studio Interface
1. Execute `langgraph dev`
2. Acesse o Studio pelo navegador
3. Teste agentes visualmente
4. Veja grafos em tempo real
5. Debug interativo

## 🔧 Troubleshooting

### ❌ **Python Version**
- **Problema**: LangGraph dev requer Python 3.11+
- **Solução**: Use `python3.12` e virtual environment

### ❌ **API Keys**
- **Problema**: Erros de autenticação
- **Solução**: Verifique se as keys estão corretas no `.env`

### ❌ **Dependências**
- **Problema**: Biblioteca não encontrada
- **Solução**: `pip install -r requirements.txt`

## 📈 Próximos Passos

### Funcionalidades Futuras
- [ ] **Paralelismo real** no Swarm Agent
- [ ] **Conditional routing** baseado em conteúdo
- [ ] **Memory persistence** entre execuções
- [ ] **Custom tools** integrados
- [ ] **Multi-modal agents** (texto + imagem)

### Melhorias de Performance
- [ ] **Streaming responses** em tempo real
- [ ] **Caching** de resultados
- [ ] **Batch processing** para múltiplas consultas
- [ ] **Load balancing** entre workers

---

## 🎯 **Como Testar Agora**

### Opção 1: Chat Rápido
```bash
python3 interface_chat.py
```

### Opção 2: Studio Completo
```bash
source venv_langgraph/bin/activate
langgraph dev
# Acesse: https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024
```

### Opção 3: Testes Automatizados
```bash
python3 teste_agentes.py
```

**🎉 Aproveite explorando os agentes e vendo o tracing no LangSmith!**