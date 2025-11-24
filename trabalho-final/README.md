# Especificação do trabalho de Orientação a Objetos

Maior biblioteca pública da Europa tem 10 andares, jardim suspenso e wi-fi.

[https://entretenimento.uol.com.br/noticias/redacao/2013/09/18/maior-biblioteca-publica-da-europa-tem-10-andares-jardim-suspenso-e-wi-fi.htm?cmpid=copiaecolaLinks](https://entretenimento.uol.com.br/noticias/redacao/2013/09/18/maior-biblioteca-publica-da-europa-tem-10-andares-jardim-suspenso-e-wi-fi.htm?cmpid=copiaecolaLinks)

Esqueça a imagem de livros de páginas amareladas, acumulados em prateleiras poeirentas. Combinando arquitetura, inovações e raridades shakespearianas, a maior biblioteca pública da Europa em número de visitantes redefine o conceito de local de conhecimento. Localizada a cerca de 2 horas de Londres, a nova biblioteca de Birmingham deve atrair 3,5 milhões de frequentadores por ano, de acordo com as expectativas da organização. Com wi-fi gratuito em seus 10 andares e jardins suspensos, o prédio faz parte do plano de renovação da segunda maior cidade inglesa, mas já serve como referência a outras grandes bibliotecas no velho continente.

O UOL visitou o local, inaugurado no dia 3 de setembro pela jovem paquistanesa Malala Yousafzai. A ativista, que foi levada para Birmingham para receber tratamento após ser baleada pelo Talibã por defender a educação de meninas em seu país, mora atualmente na cidade. Em um momento em que o governo britânico tem fechado bibliotecas públicas pelo país, abatidas pela recessão, os números estimados para o espaço impressionam.

O prédio de 31 mil metros quadrados foi projeto por arquitetos holandeses para abrigar um milhão de volumes impressos – o maior acervo público no Reino Unido. Desses, 400 mil estão disponíveis para o público.

O texto acima fala sobre a maior biblioteca pública da Europa. Outras grandes e importantes bibliotecas mundo a fora expõem uma grande quantidade de livros que podem ser emprestados a diferentes pessoas mundo a fora, o que requer sistemas capazes de registrar e realizar empréstimos e guardar históricos por muito tempo.

---

## Objetivo do Trabalho

Na implementação e na apresentação de um programa em Python que simule algumas das principais funcionalidades de um sistema de biblioteca. A ideia é implementar algoritmos com propósito de permitir ao usuário gerenciar sua situação de renovação e multa na biblioteca sem que seja necessário interagir com um bibliotecário.

Cada grupo deverá criar uma empresa de software fictícia (com logomarca e nome) que será a desenvolvedora do programa de Empréstimos, (que também terá logomarca e nome). A ideia é que, além da implementação do programa, o grupo trace estratégias para vender seu produto ao público (isto é, os demais alunos da turma que estiverem assistindo à apresentação, além do professor).

---

## O que deve ser feito?

### 1) A implementação de um programa em Python que permita:
- Validação do Usuário;
- Listagem de Empréstimos;
- Listagem de Livros.

### 2) A apresentação do programa desenvolvido, contendo:
- Nome da empresa e Logomarca (fictício);
- Breve história da empresa de tecnologia (fictício). Essa história fará parte do seu sistema também e deverá aparecer em um item de Menu **Sobre** ou **About**;
- Funcionários da empresa (fictício, onde cada membro do grupo deverá ter uma função na empresa, como desenvolvedor, analista de sistema, testador e etc);
- Breve explicação sobre o programa desenvolvido;
- Principais funcionalidades do programa (explicação do código fonte das principais funções implementadas – Sugiro usar prints de funções).

A duração da apresentação pelo grupo não deverá ultrapassar **15 minutos**. Tempo gasto a mais ou a menos acarretará em decréscimo da nota.

---

## Quais são as regras para a implementação?

Como se trata de um trabalho final de disciplina, a ideia é que sejam utilizados todos os conceitos vistos em sala de aula (isto é, as boas práticas na construção de algoritmos, uso de estruturas de dados corretas e demais estruturas apresentadas).

Em resumo, deve-se obrigatoriamente usar:
- Boas práticas de implementação de algoritmos;
- Estruturas de Seleção, Repetição, Homogêneas e Heterogêneas;
- Arquivos.

---

## Quais são as entregas do trabalho?

Cada grupo deverá entregar o projeto desenvolvido (isto é, todos os arquivos gerados na implementação) e os slides da apresentação do trabalho, **em PDF**.  
Tudo deve ser enviado por e-mail até as **23:59 do dia da apresentação**.  
Pode-se enviar via URL do Git todos os fontes do trabalho.

---

## O Negócio: Sistema de Biblioteca

O programa deverá, inicialmente, verificar se o login e a senha informados pelo usuário são de algum usuário válido.  
O programa deverá negar acesso a usuários inválidos, mostrando mensagem de erro.  
O programa deverá permitir acesso a usuários válidos direcionando-os para o menu de opções.  
O sistema exibirá todos os dados do Grupo que está desenvolvendo, bem como os dados da empresa fictícia, na tela.

---

## Informações Técnicas

Os arquivos `.txt` criados deverão ser manipulados pelo programa desenvolvido, sendo que cada um cumpre um objetivo específico:

- **pasta do projeto:** lugar para colocar o código desenvolvido e os arquivos `.txt`.
- **usuarios.txt:** arquivo contendo informações dos usuários do sistema da biblioteca.  
  Estrutura: código do usuário, nome, tipo de usuário (Cliente ou Bibliotecário), login e senha de acesso.
- **livros.txt:** arquivo contendo as informações dos livros existentes na biblioteca.  
  Estrutura: código do livro, nome do livro e nome do autor.
- **emprestimos.txt:** arquivo que contém as informações dos empréstimos realizados.  
  Estrutura: código do empréstimo, código do cliente, código do livro e data do empréstimo.  
  Pode haver até **3 registros para um mesmo código de empréstimo**.

---

## Extra: Opções do Menu Console

### Primeiro menu:
- Informe o login do usuário:
- Informe a senha do usuário:

### Segundo menu (caso usuário válido – tipo: cliente):

- Visualizar Empréstimos
- Visualizar Livros
- Sobre
- Sair


**Obs:** além das opções, o menu do programa poderá conter outras informações, como nome da empresa desenvolvedora, nome do programa etc.  
Também podem ser usados caracteres diversos para formatação da saída.

---

## Dicas e Sugestões

- Utilize tratamento de exceções para evitar erros de execução.  
- Aplique funções e classes para modularizar o código.  
- Estruture o sistema com boas práticas de Orientação a Objetos.  
- Inclua comentários explicativos nas principais partes do código.  
- Personalize o programa e a apresentação com criatividade e clareza.
