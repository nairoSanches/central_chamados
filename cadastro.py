titulo = input("Título da solicitação: ").strip()
prioridade = input("Prioridade (1, 2, 3): ").strip()

if titulo and prioridade in ("1", "2", "3"):
    print("Solicitação cadastrada:", titulo, "com prioridade", prioridade)
else:
    print("Dados Inválidos, tente novamente!") 