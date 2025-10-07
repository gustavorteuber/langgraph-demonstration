#!/usr/bin/env python3

import os
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage

load_dotenv()

from agente_supervisor import graph as supervisor_graph
from agente_swarm import graph as swarm_graph

def chat_with_supervisor():
    print("🤖 Chat com Supervisor Agent")
    print("Digite 'sair' para voltar ao menu principal\n")
    
    while True:
        user_input = input("Você: ")
        if user_input.lower() in ['sair', 'exit', 'quit']:
            break
            
        try:
            initial_state = {
                "messages": [HumanMessage(content=user_input)]
            }
            
            print("\n🔄 Processando com Supervisor Agent...")
            result = supervisor_graph.invoke(initial_state)
            
            print("\n📋 Resposta do Supervisor:")
            for i, message in enumerate(result.get("messages", []), 1):
                if hasattr(message, 'content') and message.content:
                    # Pula a mensagem original do usuário
                    if isinstance(message, HumanMessage) and message.content == user_input:
                        continue
                    
                    # Exibe mensagens do sistema de forma formatada
                    if isinstance(message, AIMessage):
                        print(f"🤖 {message.content}")
                    else:
                        print(f"💬 {message.content}")
            print()
            
        except Exception as e:
            print(f"❌ Erro: {e}\n")

def chat_with_swarm():
    print("🤖 Chat com Swarm Agent")
    print("Digite 'sair' para voltar ao menu principal\n")
    
    while True:
        user_input = input("Você: ")
        if user_input.lower() in ['sair', 'exit', 'quit']:
            break
            
        try:
            initial_state = {
                "messages": [HumanMessage(content=user_input)]
            }
            
            print("\n🔄 Processando com Swarm Agent...")
            result = swarm_graph.invoke(initial_state)
            
            print("\n📋 Resposta do Swarm:")
            for i, message in enumerate(result.get("messages", []), 1):
                if hasattr(message, 'content') and message.content:
                    # Pula a mensagem original do usuário
                    if isinstance(message, HumanMessage) and message.content == user_input:
                        continue
                    
                    # Exibe mensagens do sistema de forma formatada
                    if isinstance(message, AIMessage):
                        print(f"🤖 {message.content}")
                    else:
                        print(f"💬 {message.content}")
            print()
            
        except Exception as e:
            print(f"❌ Erro: {e}\n")

def main_menu():
    print("🚀 Interface de Chat - LangGraph Agents")
    print("=" * 50)
    
    while True:
        print("\nEscolha uma opção:")
        print("1. Chat com Supervisor Agent")
        print("2. Chat com Swarm Agent")
        print("3. Sair")
        
        choice = input("\nSua escolha (1-3): ").strip()
        
        if choice == "1":
            print()
            chat_with_supervisor()
        elif choice == "2":
            print()
            chat_with_swarm()
        elif choice == "3":
            print("\n👋 Até mais!")
            break
        else:
            print("❌ Opção inválida. Tente novamente.")

if __name__ == "__main__":
    print("📊 LangSmith tracing ativo em: https://smith.langchain.com/")
    print("🔗 Projeto: pr-best-competitor-59\n")
    main_menu()