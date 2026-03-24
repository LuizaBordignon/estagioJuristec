#### Questão 1
Você escreveu um script de Web Scraping utilizando *Requests* que parou de funcionar. Você constatou as seguintes questões:
- A tabela de dados não aparece mais no HTML retornado. Ao abrir o site no seu navegador normalmente, a tabela demora uns 2 segundo para aparecer na tela.
- Após você tentar rodar o script algumas vezes para testar, o site começou a bloquear suas requisições e retornar o erro 403 para a sua máquina.

Explique, em texto (não é necessário código, apenas a lógica), como você investigaria e resolveria esses dois problemas de forma autônoma. Quais ferramentas, bibliotecas Python ou estratégias você utilizaria para contornar essa situação? Por quê?

R:

Referente o problema número 1, isso acontece porque provavelmente os dados estão vindo via API, e o Requests recebe apenas o HTML estático inicial e encerra a requisição. Ele não executa JavaScript, então os dados que a página carrega dinamicamente depois nunca são coletados.

Para investigar essa situação, precisaria entender se realmente os dados estão vindo pela API ou diretamente via JavaScript. Abriria o site e apertaria f12, para acessar o DevTools do navegador.
Em Network, filtraria por XHR ou Fetch e recarregaria a página. Analisaria as requisições chegando.

Provavelmente teria essas duas opções:

Existe uma requisição separada buscando os dados. Ou seja, a tabela vem via API.
Ou, não há requisição separada, os dados chegam junto com o javascript.

Caso exista uma API que busque esses dados: configuraria o request para chamar a URL que puxa essas informações sem precisar do site principal. Isso é mais rápido, mais limpo e mais estável do que tentar pegar o HTML renderizado.

Se o site não houver API, é necessário utilizar uma ferramenta que execute o JavaScript como um navegador real faria. Podendo ser o Selenium ou Playwright.
Essas duas ferramentas, abrem um navegador de verdade, executam o JavaScript da página e aguardam o conteúdo dinâmico carregar antes de extrair o HTML completo. 

Referente ao problema número 2, o erro 403 indica, acesso proibido. Devido rodar várias vezes o bot, o site entendeu o comportamento como bot pois as requisições vieram sem os headers que navegadores reais enviam, como o User-Agent, e em alta frequência em poucos segundos. Para resolver, aplicaria as duas estratégias juntas: adicionar pausas de 2 a 5 segundos entre as requisições e configurar os headers imitando um navegador real, incluindo o User-Agent, porque quando um humano acessa um site, automaticamente gera um Request Headers, são as informações que o navegador envia junto com o pedido. Em último caso, utilizar proxy para acessar o site sem bloqueios.