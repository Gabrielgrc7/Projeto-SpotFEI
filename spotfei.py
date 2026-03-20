def telainicial():
    print("███████╗██████╗  ██████╗  ████████╗██╗             ||  ⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣤⣶⣾⣿⣿⣷⣶⣤⣄⠀⠀⠀⠀⠀⠀  ")
    print("██╔════╝██╔══██╗██╔════██╗╚══██╔══╝██║             ||         ⢀⣾⣿⡟⠋⠁⠀⠀⠈⠙⣿⣿⣷⡄⠀⠀⠀⠀  ")
    print("███████╗██████╔╝██║    ██║   ██║   ██║             ||         ⣼⣿⠏⠀⠀⠀⠀         ⠙⣿⣿⣧⠀⠀⠀⠀ ")
    print("╚════██║██╔═══╝ ██║    ██║   ██║   ██║             ||      ⠀⠀⢰⣿⣿⠀⠀⢀⣠⣤⣤⣄⡀⠀⢹⣿⣿⡆⠀⠀⠀ ")
    print("███████║██║      ╚██████╔╝   ██║   ██║             ||       ⠀⢸⣿⣿⠀⢰⣿⣿⣿⣿⣿⣿⣧⠈⣿⣿⣿⠀⠀⠀ ")
    print("╚══════╝╚═╝       ╚═════╝    ╚═╝   ╚═╝             ||        ⠘⣿⣿⡄⠸⠿⠿⠿⠿⠿⠿⠇⠀⣸⣿⣿⠃⠀⠀ ")
    print("       ███████╗  ███████╗  ██╗                     ||         ⠀⠹⣿⣿⣦⣀⠀⠀⠀⣀⣤⣶⣿⣿⠟⠀⠀⠀⠀ ")
    print("       ██╔════╝  ██╔════╝  ██║                     ||           ⠈⠛⠿⣿⣿⣿⣿⣿⠿⠛⠉⠀⠀⠀⠀⠀  ")
    print("       █████╗    █████╗    ██║")
    print("       ██╔══╝    ██╔════╝  ██║")
    print("       ██║       ███████╗  ██║")
    print("       ╚═╝       ╚══════╝  ╚═╝")
    print("--------------------------------------")
    print("Bem vindo ao Spotifei!")
    main()

def main():
    paginalogin()

def paginalogin():
    cadastros = carregar_cadastros()
    while True:
        print("\n--- SPOTFEI ---")
        print("1. Criar conta")
        print("2. Fazer login")
        print("3. Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            criar_conta(cadastros)
        elif opcao == "2":
            usuario = login(cadastros)
            if usuario:
                menu(usuario, cadastros)
        elif opcao == "3":
            print("Saindo...")
            break
        else:
            print("Opção inválida.")

def carregar_cadastros():
    try:
        with open("cadastros.txt", "r") as arquivo:
            return eval(arquivo.read())
    except FileNotFoundError:
        return {}

def salvar_cadastros(cadastros):
    with open("cadastros.txt", "w") as arquivo:
        arquivo.write(str(cadastros))

def criar_conta(cadastros):
    nome = input("Digite um nome de usuário: ")
    if nome in cadastros:
        print("Usuário já existe.")
        return
    senha = input("Digite uma senha: ")
    cadastros[nome] = {
        "senha": senha,
        "playlists": {},
        "musicas_curtidas": []
    }
    salvar_cadastros(cadastros)
    print("Conta criada com sucesso!")

def login(cadastros):
    nome = input("Digite seu nome de usuário: ")
    senha = input("Digite sua senha: ")
    if nome in cadastros and cadastros[nome]["senha"] == senha:
        print(f"Bem-vindo, {nome}!")
        return nome
    else:
        print("Usuário ou senha incorretos.")
        return None

def menu(usuario, cadastros):
    while True:
        print("\n" + "="*25 + " MENU PRINCIPAL " + "="*25)
        opcoes_menu = {
            '1': 'Gerenciar playlists',
            '2': 'Ver músicas curtidas',
            '3': 'Curtir ou descurtir música',
            '4': 'Ver músicas disponíveis',
            '5': 'Buscar músicas em playlists',
            '6': 'Buscar músicas no banco geral',
            '7': 'Sair'
        }

        for opcao, descricao in opcoes_menu.items():
            print(f"{opcao} - {descricao}")

        escolha = input("Digite o número da opção desejada: ").strip()

        if escolha == '1':
            gerenciarplaylist(usuario)
        elif escolha == '2':
            ver_musicas_curtidas(usuario)
        elif escolha == '3':
            curtir_descurtir_musica(usuario)
        elif escolha == '4':
            musicas_disponiveis(usuario)
        elif escolha == '5':
            buscar_musica_playlists(usuario)
        elif escolha == '6':
            buscar_musica_arquivo()
        elif escolha == '7':
            print("Saindo do sistema. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")

def buscar_musica_arquivo():
    termo = input("Digite o nome da música que deseja buscar no banco geral: ").strip().lower()
    try:
        with open('musicas.txt', 'r', encoding='utf-8') as arquivo:
            musicas = [linha.strip().split(',') for linha in arquivo if linha.strip()]
        resultados = []
        for musica in musicas:
            if len(musica) == 4 and termo in musica[0].lower():
                resultados.append(musica)
        if not resultados:
            print("Nenhuma música encontrada com esse nome no banco geral.")
        else:
            print("\nMúsicas encontradas no banco geral:")
            print(f"{'Nome':25} | {'Autor':20} | {'Ano':6} | {'Gênero':15}")
            print("-" * 80)
            for nome, autor, ano, genero in resultados:
                print(f"{nome:25} | {autor:20} | {ano:6} | {genero:15}")
    except FileNotFoundError:
        print("Arquivo 'musicas.txt' não encontrado.")

def buscar_musica_playlists(usuario):
    try:
        with open("cadastros.txt", "r") as arquivo:
            cadastros = eval(arquivo.read())
    except FileNotFoundError:
        print("Nenhum cadastro encontrado.")
        return

    playlists = cadastros.get(usuario, {}).get("playlists", {})

    if not playlists:
        print("Você ainda não possui playlists com músicas.")
        return

    termo_busca = input("Digite o nome da música que deseja buscar em suas playlists: ").strip().lower()

    resultados = []
    for nome_playlist, musicas in playlists.items():
        for musica in musicas:
            if termo_busca in musica.lower():
                resultados.append((nome_playlist, musica))

    if not resultados:
        print("Nenhuma música encontrada com esse nome em suas playlists.")
    else:
        print("\nMúsicas encontradas em suas playlists:")
        for idx, (playlist, musica) in enumerate(resultados, 1):
            print(f"{idx}. {musica} (na playlist: {playlist})")

def gerenciarplaylist(usuario):
    while True:
        print(f"\n--- GERENCIAR PLAYLISTS ({usuario}) ---")
        print("1. Ver playlists")
        print("2. Criar nova playlist")
        print("3. Excluir playlist")
        print("4. Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            ver_playlists(usuario, origem='gerenciar')
        elif opcao == "2":
            adicionar_playlist(usuario)
        elif opcao == "3":
            excluir_playlist(usuario)
        elif opcao == "4":
            break
        else:
            print("Opção inválida.")

def ver_playlists(usuario, origem='menu'):
    nome_arquivo = f'playlists_{usuario}.txt'
    try:
        with open(nome_arquivo, 'r') as arquivo:
            playlists = arquivo.readlines()

        if playlists:
            print(f"\nPlaylists disponíveis de {usuario}:")
            for idx, playlist in enumerate(playlists, 1):
                print(f"{idx}. {playlist.strip()}")
            criar_playlist_opcao(usuario, origem)
        else:
            print("Nenhuma playlist encontrada.")
            criar_playlist_opcao(usuario, origem)
    except FileNotFoundError:
        print("Nenhuma playlist cadastrada ainda.")
        criar_playlist_opcao(usuario, origem)

def criar_playlist_opcao(usuario, origem='menu'):
    opcao = input("Deseja criar uma nova playlist? (S/N): ").strip().lower()
    
    if opcao == 's':
        adicionar_playlist(usuario)
    elif opcao == 'n':
        print("Voltando ao menu anterior...")
        if origem == 'gerenciar':
            gerenciarplaylist(usuario)
        elif origem == 'musica':
            adicionar_remover_musicas(usuario)
        else:
            return
    else:
        print("Opção inválida. Tente novamente.")
        criar_playlist_opcao(usuario, origem)

def adicionar_playlist(usuario):
    nome_playlist = input("Digite o nome da nova playlist: ").strip()
    nome_arquivo_playlists = f'playlists_{usuario}.txt'

    playlists = []
    try:
        with open(nome_arquivo_playlists, 'r') as arquivo:
            playlists = [linha.strip() for linha in arquivo.readlines()]
    except FileNotFoundError:
        pass

    if nome_playlist in playlists:
        print("Playlist já existe.")
        return

    with open(nome_arquivo_playlists, 'a') as arquivo:
        arquivo.write(nome_playlist + "\n")

    nome_playlist_arquivo = f'playlist_{usuario}_{nome_playlist}.txt'
    with open(nome_playlist_arquivo, 'w') as arquivo:
        pass

    print(f"Playlist '{nome_playlist}' criada com sucesso!")

def excluir_playlist(usuario):
    nome_playlist = f'playlists_{usuario}.txt'
    try:
        with open(nome_playlist, 'r') as arquivo:
            playlists = [linha.strip() for linha in arquivo.readlines()]
    except FileNotFoundError:
        print("Nenhuma playlist para excluir.")
        return

    if not playlists:
        print("Nenhuma playlist para excluir.")
        return

    print("\nPlaylists:")
    for idx, p in enumerate(playlists, 1):
        print(f"{idx}. {p}")

    escolha = input("Digite o número da playlist que deseja excluir: ").strip()
    if not escolha.isdigit() or int(escolha) < 1 or int(escolha) > len(playlists):
        print("Opção inválida.")
        return

    idx = int(escolha) - 1
    playlist_para_excluir = playlists.pop(idx)

    with open(nome_playlist, 'w') as arquivo:
        for p in playlists:
            arquivo.write(p + "\n")

    nome_playlist_arquivo = f'playlist_{usuario}_{playlist_para_excluir}.txt'
    import os
    if os.path.exists(nome_playlist_arquivo):
        os.remove(nome_playlist_arquivo)

    print(f"Playlist '{playlist_para_excluir}' excluída com sucesso!")

def adicionar_remover_musicas(usuario):
    while True:
        print(f"\n--- ADICIONAR / REMOVER MÚSICAS ({usuario}) ---")
        print("1. Adicionar música a uma playlist")
        print("2. Remover música de uma playlist")
        print("3. Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionar_musica(usuario)
        elif opcao == "2":
            remover_musica(usuario)
        elif opcao == "3":
            break
        else:
            print("Opção inválida. Tente novamente.")

def adicionar_musica(usuario):
    nome_arquivo_playlists = f'playlists_{usuario}.txt'

    try:
        with open(nome_arquivo_playlists, 'r') as arquivo:
            playlists = [linha.strip() for linha in arquivo.readlines()]
    except FileNotFoundError:
        print("Você não tem playlists criadas ainda.")
        return

    if not playlists:
        print("Você não tem playlists criadas ainda.")
        return

    print("\nSuas playlists:")
    for idx, p in enumerate(playlists, 1):
        print(f"{idx}. {p}")

    escolha = input("Escolha a playlist para adicionar música: ").strip()
    if not escolha.isdigit() or int(escolha) < 1 or int(escolha) > len(playlists):
        print("Opção inválida.")
        return

    playlist_selecionada = playlists[int(escolha) - 1]
    nome_arquivo_musicas = f'playlist_{usuario}_{playlist_selecionada}.txt'

    musica = input("Digite o nome da música para adicionar: ").strip()
    if not musica:
        print("Nome da música não pode ser vazio.")
        return

    try:
        with open(nome_arquivo_musicas, 'r') as arquivo:
            musicas = [linha.strip() for linha in arquivo.readlines()]
    except FileNotFoundError:
        musicas = []

    if musica in musicas:
        print("Essa música já está na playlist.")
        return

    with open(nome_arquivo_musicas, 'a') as arquivo:
        arquivo.write(musica + "\n")

    print(f"Música '{musica}' adicionada na playlist '{playlist_selecionada}'.")

def remover_musica(usuario):
    nome_arquivo_playlists = f'playlists_{usuario}.txt'

    try:
        with open(nome_arquivo_playlists, 'r') as arquivo:
            playlists = [linha.strip() for linha in arquivo.readlines()]
    except FileNotFoundError:
        print("Você não tem playlists criadas ainda.")
        return

    if not playlists:
        print("Você não tem playlists criadas ainda.")
        return

    print("\nSuas playlists:")
    for idx, p in enumerate(playlists, 1):
        print(f"{idx}. {p}")

    escolha = input("Escolha a playlist para remover música: ").strip()
    if not escolha.isdigit() or int(escolha) < 1 or int(escolha) > len(playlists):
        print("Opção inválida.")
        return

    playlist_selecionada = playlists[int(escolha) - 1]
    nome_arquivo_musicas = f'playlist_{usuario}_{playlist_selecionada}.txt'

    try:
        with open(nome_arquivo_musicas, 'r') as arquivo:
            musicas = [linha.strip() for linha in arquivo.readlines()]
    except FileNotFoundError:
        print("Essa playlist não tem músicas.")
        return

    if not musicas:
        print("Essa playlist não tem músicas.")
        return

    print(f"\nMúsicas na playlist '{playlist_selecionada}':")
    for idx, m in enumerate(musicas, 1):
        print(f"{idx}. {m}")

    escolha_musica = input("Escolha o número da música para remover: ").strip()
    if not escolha_musica.isdigit() or int(escolha_musica) < 1 or int(escolha_musica) > len(musicas):
        print("Opção inválida.")
        return

    idx_musica = int(escolha_musica) - 1
    musica_removida = musicas.pop(idx_musica)

    with open(nome_arquivo_musicas, 'w') as arquivo:
        for m in musicas:
            arquivo.write(m + "\n")

    print(f"Música '{musica_removida}' removida da playlist '{playlist_selecionada}'.")

def ver_musicas_curtidas(usuario):
    try:
        with open("cadastros.txt", "r") as arquivo:
            cadastros = eval(arquivo.read())
    except FileNotFoundError:
        print("Nenhum cadastro encontrado.")
        return

    musicas_curtidas = cadastros.get(usuario, {}).get("musicas_curtidas", [])
    if not musicas_curtidas:
        print("Você ainda não curtiu nenhuma música.")
    else:
        print("\nMúsicas curtidas:")
        for idx, musica in enumerate(musicas_curtidas, 1):
            print(f"{idx}. {musica}")

def curtir_descurtir_musica(usuario):
    try:
        with open("cadastros.txt", "r") as arquivo:
            cadastros = eval(arquivo.read())
    except FileNotFoundError:
        print("Nenhum cadastro encontrado.")
        return

    musicas_curtidas = cadastros.get(usuario, {}).get("musicas_curtidas", [])

    acao = input("Digite 'c' para curtir uma música ou 'd' para descurtir: ").strip().lower()
    if acao == 'c':
        musica = input("Digite o nome da música para curtir: ").strip()
        if musica in musicas_curtidas:
            print("Você já curtiu essa música.")
        else:
            musicas_curtidas.append(musica)
            cadastros[usuario]["musicas_curtidas"] = musicas_curtidas
            salvar_cadastros(cadastros)
            print(f"Música '{musica}' curtida com sucesso!")
    elif acao == 'd':
        if not musicas_curtidas:
            print("Você não tem músicas curtidas para descurtir.")
            return
        print("\nMúsicas curtidas:")
        for idx, musica in enumerate(musicas_curtidas, 1):
            print(f"{idx}. {musica}")
        escolha = input("Digite o número da música para descurtir: ").strip()
        if not escolha.isdigit() or int(escolha) < 1 or int(escolha) > len(musicas_curtidas):
            print("Opção inválida.")
            return
        idx = int(escolha) - 1
        musica_removida = musicas_curtidas.pop(idx)
        cadastros[usuario]["musicas_curtidas"] = musicas_curtidas
        salvar_cadastros(cadastros)
        print(f"Música '{musica_removida}' descurtida com sucesso!")
    else:
        print("Opção inválida.")

def musicas_disponiveis(usuario):
    try:
        with open('musicas.txt', 'r', encoding='utf-8') as arquivo:
            musicas = [linha.strip().split(',') for linha in arquivo if linha.strip()]

        if not musicas:
            print("Nenhuma música cadastrada.")
            return

        print("\n" + "=" * 25 + " Músicas Cadastradas " + "=" * 25)
        print(f"{'Nome':25} | {'Autor':20} | {'Ano':6} | {'Gênero':15}")
        print("-" * 80)

        for musica in musicas:
            if len(musica) == 4:
                nome, autor, ano, genero = musica
                print(f"{nome:25} | {autor:20} | {ano:6} | {genero:15}")

        print("=" * 80 + "\n")
        print("==============================================================")
        print("O que você deseja fazer agora?")
        acoes_musicas = {
            '1': 'Adicionar música a uma playlist',
            '2': 'Curtir ou descurtir uma música',
            '3': 'Adicionar ou remover música do seu banco',
            '4': 'Voltar ao menu principal',
            '5': 'Buscar música pelo nome no banco geral'
        }

        for opcao, descricao in acoes_musicas.items():
            print(f"{opcao} - {descricao}")

        escolha_musica = input("Digite o número da opção desejada: ").strip()
        if escolha_musica == '1':
            adicionar_remover_musicas(usuario)
        elif escolha_musica == '2':
            curtir_descurtir_musica(usuario)
        elif escolha_musica == '3':
            adicionar_remover_musicas(usuario)
        elif escolha_musica == '4':
            return
        elif escolha_musica == '5':
            buscar_musica_arquivo()
        else:
            print("Opção inválida. Tente novamente.")
            musicas_disponiveis(usuario)

    except FileNotFoundError:
        print("Arquivo 'musicas.txt' não encontrado.")

if __name__ == "__main__":
    telainicial()