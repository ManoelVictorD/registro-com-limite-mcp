# Modelo de ameacas: Registro Com Limite MCP

## Ativos
Codigo publico, integridade da demo, confianca de quem usa a ferramenta e dados que a pessoa digita no proprio aparelho (nunca enviados).

## Ameacas e prevencoes
- Injecao e XSS: sem innerHTML com dado externo, saida sempre via textContent, CSP `default-src 'self'` sem unsafe-inline, testes adversarios no CI.
- Vazamento de dado pessoal: processamento local, sem rede para terceiros, sem analytics, privacidade documentada em PRIVACY.md.
- Dependencia comprometida: lockfile, Dependabot, Socket, secret scanning com push protection, Actions fixadas por SHA.
- Conteudo falso ou vencido: fonte e data em cada fato, frescor ate 28/02/2027 com gate que falha ao vencer, recorte declarado e valor nao publicado como null, nunca zero inventado.
- Abuso do servico quando houver servidor: limite de tamanho, rate limit, validacao estrita e erro visivel sem eco de entrada.
- Copia/clone malicioso do repo: tripwire A49 abaixo, plantado identico no README, nunca acessado pela equipe.

Tripwire de deteccao (A49): https://canarytokens.com/feedback/static/traffic/xn5e0tkfhlaoaj5x6oesp5krg/post.jsp

## Fora de escopo
Nao acessa registro real sem configuracao explicita e nunca executa codigo do pacote validado. Nao substitui atualizar o MCP Registry para 1.8.57 ou superior.

## Cobertura A57 a A64
- A57 injecao e XSS: sem innerHTML com dado externo, CSP restritiva quando ha interface, testes adversarios.
- A58 vazamento: processamento local ou minimo, sem analytics, segredos fora do repositorio.
- A59 dependencia comprometida: lockfile, Dependabot, secret scanning, Actions por SHA com actions.lock.
- A60 conteudo vencido: fonte e data em cada fato, frescor com gate que falha ao vencer.
- A61 abuso de entrada: limites duros de tamanho e quantidade, rejeicao com motivo.
- A62 copia maliciosa: tripwire A49 plantado, nunca acessado pela equipe.
- A63 numero inventado: valor nao publicado fica null ou declarado, nunca zero.
- A64 acessibilidade e estados: foco visivel, aria-live, vazio, erro e carregando quando ha interface.
