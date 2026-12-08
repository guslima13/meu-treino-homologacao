# Homologação local — Meu Treino 1.1.53/v64

Origem isolada: http://127.0.0.1:8765. Nenhum dado real copiado. Não use a URL oficial. Um caminho diferente no mesmo domínio GitHub Pages não isola IndexedDB/localStorage.

1. Extraia o ZIP. Requer Python 3 (gratuito). Windows: INICIAR.bat. Outros sistemas: python3 servidor.py.
2. O controle inicia servindo a 1.1.52/v63. Abra o app local e crie dados fictícios.
3. No controle, clique em Disponibilizar candidata. Volte ao app e confirme a atualização normal. Não importe seu backup real.
4. Faça o checklist. Para testar cache sem servidor, encerre-o ao final dos outros testes e tente reabrir o app. Não limpe o armazenamento.
5. Ctrl+C encerra o servidor. Não há alteração na produção.

O servidor ouve apenas no loopback. Use perfil dedicado à homologação. Teste no celular exige outra origem segura, não disponibilizada aqui. Os sete arquivos de cada versão têm os mesmos hashes Git da origem: oficial 67f495e7922b97d188a0549f4952ae86edbde491, candidata 74df4902e7005456600184974c0a12b8a5e1fe73. Servidor e launcher são acessórios ainda não testados em aparelho físico. Sem workflows ou publicação.
