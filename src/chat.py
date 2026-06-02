from search import search_prompt

def main():
    chain = search_prompt()

    if not chain:
        print("Erro na inicialização.")
        return
    
    print("\n--- RAG Chat Ativo ---")

    while True:
        try:
            pergunta_usuario = input("Usuário: ").strip()
            
            if pergunta_usuario.lower() in ["sair", "exit", "quit"]:
                break
                
            if not pergunta_usuario:
                continue

            print("Buscando...")

            # O invoke envia um dict, e o search.py agora usa itemgetter para tratar isso
            resposta = chain.invoke({"input": pergunta_usuario})
            
            print(f"\nAssistente: {resposta}")
            print("-" * 50 + "\n")

        except Exception as e:
            print(f"\nErro na execução: {e}")

if __name__ == "__main__":
    main()