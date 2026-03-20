Spotifei

Projeto desenvolvido em Python que simula, no terminal, o funcionamento básico de um aplicativo de streaming de músicas, inspirado no Spotify.
Este foi o primeiro projeto desenvolvido para avaliação acadêmica, com foco na aplicação prática dos conceitos fundamentais de programação. A implementação prioriza clareza, organização e funcionamento completo do sistema.

Descrição:
O sistema permite que usuários criem contas, façam login e gerenciem suas próprias playlists. Além disso, é possível interagir com um banco de músicas, realizar buscas e manter uma lista de músicas curtidas.
Toda a interação acontece via terminal, por meio de menus simples e objetivos. Os dados são persistidos localmente utilizando arquivos .txt, permitindo que as informações sejam mantidas entre execuções.

Funcionalidades:
Cadastro e autenticação de usuários
Listagem de músicas disponíveis
Busca de músicas no banco geral
Curtir e descurtir músicas
Visualização de músicas curtidas
Criação e exclusão de playlists
Listagem de playlists do usuário
Adição e remoção de músicas em playlists
Busca de músicas dentro das playlists
Estrutura de arquivos

O sistema utiliza arquivos locais para armazenamento de dados:
cadastros.txt
Armazena os dados dos usuários, incluindo credenciais, playlists e músicas curtidas.
musicas.txt
Contém o banco geral de músicas no formato:
Nome da Música,Autor,Ano,Gênero
playlists_<usuario>.txt
Lista as playlists criadas por cada usuário.
playlist_<usuario>_<nome>.txt
Armazena as músicas de uma playlist específica.

Execução:
Para executar o projeto:
Certifique-se de ter o Python 3 instalado
No diretório do projeto, execute:
python spotfei.py
O programa iniciará exibindo a tela inicial e, em seguida, o menu de login.

Objetivo do projeto:
O projeto foi desenvolvido com o objetivo de consolidar conhecimentos iniciais em programação, incluindo:
Uso de funções e modularização
Estruturas condicionais e de repetição
Manipulação de arquivos
Organização de lógica de um sistema completo
Além disso, busca simular, de forma simplificada, o funcionamento de uma aplicação real, aproximando o aprendizado acadêmico de um contexto prático.

Considerações finais:
Por se tratar de um projeto inicial, algumas decisões de implementação foram feitas priorizando simplicidade e entendimento do código. Ainda assim, o sistema cobre um conjunto consistente de funcionalidades e representa uma base sólida para evoluções futuras.
