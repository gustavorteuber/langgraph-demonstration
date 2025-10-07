from typing import Annotated, List
from typing_extensions import TypedDict
import os
from dotenv import load_dotenv

from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langchain_openai import ChatOpenAI

from langgraph.graph import StateGraph, START, END

load_dotenv()


class SwarmState(TypedDict):
    messages: Annotated[list, "The messages in the conversation"]


def task_distributor(state: SwarmState):
    # Pega a última mensagem do usuário para processar
    user_message = ""
    for msg in reversed(state["messages"]):
        if isinstance(msg, HumanMessage):
            user_message = msg.content
            break
    
    return {
        "messages": state["messages"] + [AIMessage(content=f"🔄 Distribuidor: Iniciando processamento da solicitação: '{user_message}'. Ativando 3 trabalhadores especializados...")]
    }


def worker_1(state: SwarmState):
    llm = ChatOpenAI(model="gpt-4o-mini")
    
    # Pega a última mensagem do usuário para análise
    user_message = ""
    for msg in reversed(state["messages"]):
        if isinstance(msg, HumanMessage):
            user_message = msg.content
            break
    
    system_prompt = """Você é o Trabalhador-1, especializado em análise de mercado.
    Analise tendências de mercado, dados de concorrência e oportunidades relacionadas à solicitação do usuário.
    Responda em português de forma concisa e relevante."""
    
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=f"Analise do ponto de vista de mercado: {user_message}")
    ]
    response = llm.invoke(messages)
    
    return {
        "messages": state["messages"] + [AIMessage(content=f"📊 Trabalhador-1 (Análise de Mercado): {response.content}")]
    }


def worker_2(state: SwarmState):
    llm = ChatOpenAI(model="gpt-4o-mini")
    
    # Pega a última mensagem do usuário para análise
    user_message = ""
    for msg in reversed(state["messages"]):
        if isinstance(msg, HumanMessage):
            user_message = msg.content
            break
    
    system_prompt = """Você é o Trabalhador-2, especializado em criação de conteúdo e estratégia.
    Gere ideias criativas, estratégias de comunicação e soluções inovadoras relacionadas à solicitação.
    Responda em português de forma concisa e criativa."""
    
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=f"Crie estratégias e ideias para: {user_message}")
    ]
    response = llm.invoke(messages)
    
    return {
        "messages": state["messages"] + [AIMessage(content=f"✨ Trabalhador-2 (Estratégia e Conteúdo): {response.content}")]
    }


def worker_3(state: SwarmState):
    llm = ChatOpenAI(model="gpt-4o-mini")
    
    # Pega a última mensagem do usuário para análise
    user_message = ""
    for msg in reversed(state["messages"]):
        if isinstance(msg, HumanMessage):
            user_message = msg.content
            break
    
    system_prompt = """Você é o Trabalhador-3, especializado em análise técnica e implementação.
    Analise aspectos técnicos, viabilidade, requisitos e forneça recomendações práticas.
    Responda em português de forma concisa e técnica."""
    
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=f"Analise tecnicamente e forneça recomendações para: {user_message}")
    ]
    response = llm.invoke(messages)
    
    return {
        "messages": state["messages"] + [AIMessage(content=f"🔧 Trabalhador-3 (Análise Técnica): {response.content}")]
    }


def coordinator(state: SwarmState):
    # Coleta todas as análises dos trabalhadores
    analyses = []
    for msg in state["messages"]:
        if isinstance(msg, AIMessage):
            if "Trabalhador-1" in msg.content:
                analyses.append("📊 Análise de Mercado")
            elif "Trabalhador-2" in msg.content:
                analyses.append("✨ Estratégia e Conteúdo")
            elif "Trabalhador-3" in msg.content:
                analyses.append("🔧 Análise Técnica")
    
    summary = f"🎯 Coordenador: Análise do swarm concluída! Perspectivas coletadas: {', '.join(analyses)}. Todos os trabalhadores especializados contribuíram com suas análises específicas."
    
    return {
        "messages": state["messages"] + [AIMessage(content=summary)]
    }


workflow = StateGraph(SwarmState)

workflow.add_node("task_distributor", task_distributor)
workflow.add_node("worker_1", worker_1)
workflow.add_node("worker_2", worker_2)  
workflow.add_node("worker_3", worker_3)
workflow.add_node("coordinator", coordinator)

workflow.add_edge(START, "task_distributor")
workflow.add_edge("task_distributor", "worker_1")
workflow.add_edge("worker_1", "worker_2")
workflow.add_edge("worker_2", "worker_3")
workflow.add_edge("worker_3", "coordinator")
workflow.add_edge("coordinator", END)

graph = workflow.compile()

# Configuração para LangSmith - Input plaintext
def process_plaintext_input(user_input: str) -> dict:
    """Processa input plaintext para o swarm agent"""
    initial_state = {
        "messages": [HumanMessage(content=user_input)]
    }
    return graph.invoke(initial_state)