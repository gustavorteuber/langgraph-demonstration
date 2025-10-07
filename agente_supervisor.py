#!/usr/bin/env python3

import os
from dotenv import load_dotenv

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent
from langgraph_supervisor import create_supervisor

load_dotenv()


@tool
def pesquisar_mercado(query: str) -> str:
    """Ferramenta para pesquisar dados de mercado, tendências e concorrência.
    
    Args:
        query: Consulta sobre o que pesquisar no mercado
        
    Returns:
        Relatório de pesquisa de mercado
    """
    # Simulação de pesquisa de mercado
    if "ia" in query.lower() or "artificial" in query.lower():
        return """
        📊 RELATÓRIO DE PESQUISA - MERCADO DE IA
        
        🔍 TENDÊNCIAS PRINCIPAIS:
        • Crescimento de 35% ao ano no setor de IA
        • IA Generativa representa 40% do mercado
        • Automação empresarial em alta demanda
        
        🏢 PRINCIPAIS PLAYERS:
        • OpenAI - GPT e ChatGPT
        • Google - Bard e DeepMind
        • Microsoft - Copilot integrado
        • Anthropic - Claude
        
        💰 INVESTIMENTOS:
        • $50B investidos globalmente em 2024
        • Foco em LLMs e automação
        • Startups recebendo funding recorde
        
        📈 OPORTUNIDADES:
        • Integração com ferramentas existentes
        • IA para pequenas empresas
        • Soluções especializadas por setor
        """
    else:
        return f"""
        📊 PESQUISA DE MERCADO: {query}
        
        🔍 DADOS COLETADOS:
        • Análise de concorrentes principais
        • Tendências de crescimento identificadas
        • Segmentação de público-alvo
        • Análise de preços e posicionamento
        
        📈 INSIGHTS PRELIMINARES:
        • Mercado em expansão
        • Oportunidades de diferenciação
        • Demanda crescente identificada
        """


@tool
def analisar_dados(contexto: str) -> str:
    """Ferramenta para analisar dados e gerar insights estratégicos.
    
    Args:
        contexto: Dados ou informações para analisar
        
    Returns:
        Análise detalhada com insights e recomendações
    """
    return f"""
    📊 ANÁLISE ESTRATÉGICA
    
    🧠 INSIGHTS PRINCIPAIS:
    • Potencial de crescimento significativo identificado
    • Segmentos de mercado sub-explorados
    • Vantagens competitivas disponíveis
    
    💡 RECOMENDAÇÕES:
    1. Focar em nichos específicos inicialmente
    2. Investir em diferenciação de produto
    3. Desenvolver parcerias estratégicas
    4. Implementar estratégia de preço competitivo
    
    ⚡ PRÓXIMOS PASSOS:
    • Validar hipóteses com pesquisa primária
    • Desenvolver MVP para teste de mercado
    • Criar plano de go-to-market
    • Estabelecer métricas de sucesso
    
    🎯 PROBABILIDADE DE SUCESSO: Alta (baseada nos dados analisados)
    """


def create_supervisor_workflow():
    """Cria o workflow supervisor usando a biblioteca nativa do LangGraph"""
    
    # Modelo base
    model = ChatOpenAI(model="gpt-4o-mini", temperature=0.1)
    
    # Criar agentes especializados usando create_react_agent
    research_agent = create_react_agent(
        model=model,
        tools=[pesquisar_mercado],
        name="pesquisador_mercado",
        prompt="Você é um especialista em pesquisa de mercado. Use a ferramenta de pesquisa para coletar dados relevantes sobre mercados, tendências e concorrência. Sempre responda em português de forma detalhada."
    )
    
    analysis_agent = create_react_agent(
        model=model,
        tools=[analisar_dados],
        name="analista_estrategico", 
        prompt="Você é um analista estratégico. Use a ferramenta de análise para processar informações e gerar insights acionáveis. Sempre responda em português com recomendações práticas."
    )
    
    # Criar o supervisor usando a biblioteca nativa
    supervisor_workflow = create_supervisor(
        agents=[research_agent, analysis_agent],
        model=ChatOpenAI(model="gpt-4o-mini", temperature=0),
        prompt="""Você é um supervisor de equipe responsável por coordenar especialistas em análise de mercado.

Sua equipe inclui:
- pesquisador_mercado: Especialista em pesquisa de mercado, coleta de dados e análise de concorrência
- analista_estrategico: Especialista em análise de dados e geração de insights estratégicos

Para cada solicitação:
1. PRIMEIRO: Use pesquisador_mercado para coletar dados de mercado relevantes
2. SEGUNDO: Use analista_estrategico para analisar os dados coletados e gerar insights

Coordene a equipe de forma inteligente e sempre responda em português.
Certifique-se de que ambos os especialistas contribuam antes de finalizar.""",
        supervisor_name="supervisor_mercado",
        output_mode="full_history",
        add_handoff_messages=True
    )
    
    return supervisor_workflow


# Criar o grafo principal
workflow = create_supervisor_workflow()
graph = workflow.compile()

# Configuração para LangSmith - Input plaintext
def process_plaintext_input(user_input: str) -> dict:
    """Processa input plaintext para o supervisor agent"""
    initial_state = {
        "messages": [HumanMessage(content=user_input)]
    }
    return graph.invoke(initial_state)

if __name__ == "__main__":
    # Teste local
    print("🤖 Testando Supervisor Nativo LangGraph")
    
    test_state = {
        "messages": [HumanMessage(content="Preciso de uma análise completa do mercado de produtos de IA")]
    }
    
    try:
        result = graph.invoke(test_state)
        print("\n✅ Resultado do Supervisor Nativo:")
        
        for i, msg in enumerate(result.get("messages", []), 1):
            if hasattr(msg, 'content') and msg.content:
                print(f"\n{i}. {msg.content[:200]}...")
            elif hasattr(msg, 'tool_calls') and msg.tool_calls:
                print(f"\n{i}. [Tool Call] {msg.tool_calls}")
                
    except Exception as e:
        print(f"❌ Erro: {e}")
        import traceback
        traceback.print_exc()