titulo     = input("Título da solicitação: ").strip()
prioridade = input("Prioridade (1, 2, 3, 4): ").strip()
setor      = input("Setor responsável: ").strip()

if titulo and prioridade in ("1", "2", "3", "4") and setor:
    print("Solicitação cadastrada:", titulo, "com prioridade", prioridade, "e setor", setor)
else:
    print("Dados Inválidos, tente novamente!") 