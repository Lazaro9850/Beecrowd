# Soluções do Beecrowd

[![Testes](https://github.com/Lazaro9850/Beecrowd/actions/workflows/testes.yml/badge.svg)](https://github.com/Lazaro9850/Beecrowd/actions/workflows/testes.yml)
![Python](https://img.shields.io/badge/Python-64_soluções-3776AB?logo=python&logoColor=white)
![Java](https://img.shields.io/badge/Java-27_soluções-ED8B00?logo=openjdk&logoColor=white)

Minhas soluções para problemas do [Beecrowd](https://judge.beecrowd.com/), plataforma brasileira de programação
competitiva. São **64 problemas** resolvidos em Python, dos quais **27** também em Java. Uso este
repositório para praticar lógica e comparar como as duas linguagens resolvem o mesmo problema.

## Estrutura

```
├── python/              soluções em Python (ex_NUMERO_nome.py)
├── java/                soluções em Java (ExNUMERONome.java)
├── testes/casos.json    entradas e saídas esperadas
└── testar.py            confere todas as soluções
```

## Como executar

Você precisa de Python 3.10+ e, para as soluções em Java, de um JDK 17+.

```bash
git clone https://github.com/Lazaro9850/Beecrowd.git
cd Beecrowd

python python/ex_1001_extremamenteBasico.py
java java/Ex1001ExtremamenteBasico.java
```

O programa espera a entrada pelo teclado, no formato descrito no enunciado.

> Para enviar uma solução em Java ao Beecrowd, renomeie a classe para `Main`.

## Testes

Python e Java são conferidos com os mesmos casos, que incluem valores de limite. Os testes rodam a cada push pelo
GitHub Actions.

```bash
python testar.py              # Python e, se houver JDK, Java
python testar.py python       # só Python
python testar.py java 1036    # só o problema 1036 em Java
```

## Índice

| Nº | Problema | Python | Java |
|---|---|:---:|:---:|
| [1000](https://judge.beecrowd.com/pt/problems/view/1000) | Hello World! | [ver](python/ex_1000_helloWorld.py) | [ver](java/Ex1000HelloWorld.java) |
| [1001](https://judge.beecrowd.com/pt/problems/view/1001) | Extremamente Básico | [ver](python/ex_1001_extremamenteBasico.py) | [ver](java/Ex1001ExtremamenteBasico.java) |
| [1002](https://judge.beecrowd.com/pt/problems/view/1002) | Área do Círculo | [ver](python/ex_1002_areaDoCirculo.py) | [ver](java/Ex1002AreaDoCirculo.java) |
| [1003](https://judge.beecrowd.com/pt/problems/view/1003) | Soma Simples | [ver](python/ex_1003_somaSimples.py) | [ver](java/Ex1003SomaSimples.java) |
| [1004](https://judge.beecrowd.com/pt/problems/view/1004) | Produto Simples | [ver](python/ex_1004_produtoSimples.py) | [ver](java/Ex1004ProdutoSimples.java) |
| [1005](https://judge.beecrowd.com/pt/problems/view/1005) | Média 1 | [ver](python/ex_1005_media1.py) | [ver](java/Ex1005MediaUm.java) |
| [1006](https://judge.beecrowd.com/pt/problems/view/1006) | Média 2 | [ver](python/ex_1006_media2.py) | [ver](java/Ex1006MediaDois.java) |
| [1007](https://judge.beecrowd.com/pt/problems/view/1007) | Diferença | [ver](python/ex_1007_diferenca.py) | [ver](java/Ex1007Diferenca.java) |
| [1008](https://judge.beecrowd.com/pt/problems/view/1008) | Salário | [ver](python/ex_1008_salario.py) | [ver](java/Ex1008Salario.java) |
| [1009](https://judge.beecrowd.com/pt/problems/view/1009) | Salário com Bônus | [ver](python/ex_1009_salarioComBonus.py) | [ver](java/Ex1009SalarioComBonus.java) |
| [1010](https://judge.beecrowd.com/pt/problems/view/1010) | Cálculo Simples | [ver](python/ex_1010_calculoSimples.py) | [ver](java/Ex1010CalculoSimples.java) |
| [1011](https://judge.beecrowd.com/pt/problems/view/1011) | Esfera | [ver](python/ex_1011_esfera.py) | [ver](java/Ex1011Esfera.java) |
| [1012](https://judge.beecrowd.com/pt/problems/view/1012) | Área | [ver](python/ex_1012_area.py) | [ver](java/Ex1012Area.java) |
| [1013](https://judge.beecrowd.com/pt/problems/view/1013) | O Maior | [ver](python/ex_1013_oMaior.py) | [ver](java/Ex1013OMaior.java) |
| [1014](https://judge.beecrowd.com/pt/problems/view/1014) | Consumo | [ver](python/ex_1014_consumo.py) | [ver](java/Ex1014Consumo.java) |
| [1015](https://judge.beecrowd.com/pt/problems/view/1015) | Distância Entre Dois Pontos | [ver](python/ex_1015_distanciaEntreDoisPontos.py) | [ver](java/Ex1015DistanciaEntreDoisPontos.java) |
| [1016](https://judge.beecrowd.com/pt/problems/view/1016) | Distância | [ver](python/ex_1016_distancia.py) | [ver](java/Ex1016Distancia.java) |
| [1017](https://judge.beecrowd.com/pt/problems/view/1017) | Gasto de Combustível | [ver](python/ex_1017_gastoDeCombustivel.py) | [ver](java/Ex1017GastoDeCombustivel.java) |
| [1018](https://judge.beecrowd.com/pt/problems/view/1018) | Cédulas | [ver](python/ex_1018_cedulas.py) | [ver](java/Ex1018Cedulas.java) |
| [1019](https://judge.beecrowd.com/pt/problems/view/1019) | Conversão de Tempo | [ver](python/ex_1019_conversaoDeTempo.py) | [ver](java/Ex1019ConversaoDeTempo.java) |
| [1020](https://judge.beecrowd.com/pt/problems/view/1020) | Idade em Dias | [ver](python/ex_1020_idadeEmDias.py) | [ver](java/Ex1020IdadeEmDias.java) |
| [1021](https://judge.beecrowd.com/pt/problems/view/1021) | Notas e Moedas | [ver](python/ex_1021_notasEMoedas.py) | [ver](java/Ex1021NotasEMoedas.java) |
| [1035](https://judge.beecrowd.com/pt/problems/view/1035) | Teste de Seleção 1 | [ver](python/ex_1035_testeDeSelecao1.py) | [ver](java/Ex1035TesteDeSelecao.java) |
| [1036](https://judge.beecrowd.com/pt/problems/view/1036) | Fórmula de Bhaskara | [ver](python/ex_1036_formulaDeBhaskara.py) | [ver](java/Ex1036FormulaDeBhaskara.java) |
| [1037](https://judge.beecrowd.com/pt/problems/view/1037) | Intervalo | [ver](python/ex_1037_intervalo.py) | [ver](java/Ex1037Intervalo.java) |
| [1038](https://judge.beecrowd.com/pt/problems/view/1038) | Lanche | [ver](python/ex_1038_lanche.py) | [ver](java/Ex1038Lanche.java) |
| [1040](https://judge.beecrowd.com/pt/problems/view/1040) | Média 3 | [ver](python/ex_1040_media3.py) | [ver](java/Ex1040MediaTres.java) |
| [1041](https://judge.beecrowd.com/pt/problems/view/1041) | Coordenadas de um Ponto | [ver](python/ex_1041_coordenadasDeUmPonto.py) | - |
| [1042](https://judge.beecrowd.com/pt/problems/view/1042) | Sort Simples | [ver](python/ex_1042_sortSimples.py) | - |
| [1043](https://judge.beecrowd.com/pt/problems/view/1043) | Triângulo | [ver](python/ex_1043_triangulo.py) | - |
| [1044](https://judge.beecrowd.com/pt/problems/view/1044) | Múltiplos | [ver](python/ex_1044_multiplos.py) | - |
| [1045](https://judge.beecrowd.com/pt/problems/view/1045) | Tipos de Triângulos | [ver](python/ex_1045_tiposDeTriangulos.py) | - |
| [1046](https://judge.beecrowd.com/pt/problems/view/1046) | Tempo de Jogo | [ver](python/ex_1046_tempoDeJogo.py) | - |
| [1047](https://judge.beecrowd.com/pt/problems/view/1047) | Tempo de Jogo com Minutos | [ver](python/ex_1047_tempoDeJogoComMinutos.py) | - |
| [1048](https://judge.beecrowd.com/pt/problems/view/1048) | Aumento de Salário | [ver](python/ex_1048_aumentoDeSalario.py) | - |
| [1049](https://judge.beecrowd.com/pt/problems/view/1049) | Animal | [ver](python/ex_1049_animal.py) | - |
| [1050](https://judge.beecrowd.com/pt/problems/view/1050) | DDD | [ver](python/ex_1050_ddd.py) | - |
| [1051](https://judge.beecrowd.com/pt/problems/view/1051) | Imposto de Renda | [ver](python/ex_1051_impostoDeRenda.py) | - |
| [1052](https://judge.beecrowd.com/pt/problems/view/1052) | Mês | [ver](python/ex_1052_mes.py) | - |
| [1059](https://judge.beecrowd.com/pt/problems/view/1059) | Números Pares | [ver](python/ex_1059_numerosPares.py) | - |
| [1060](https://judge.beecrowd.com/pt/problems/view/1060) | Números Positivos | [ver](python/ex_1060_numerosPositivos.py) | - |
| [1061](https://judge.beecrowd.com/pt/problems/view/1061) | Tempo de um Evento | [ver](python/ex_1061_tempoDeUmEvento.py) | - |
| [1064](https://judge.beecrowd.com/pt/problems/view/1064) | Positivos e Média | [ver](python/ex_1064_positivosEMedia.py) | - |
| [1065](https://judge.beecrowd.com/pt/problems/view/1065) | Pares entre Cinco Números | [ver](python/ex_1065_paresEntreCincoNumeros.py) | - |
| [1066](https://judge.beecrowd.com/pt/problems/view/1066) | Pares, Ímpares, Positivos e Negativos | [ver](python/ex_1066_paresImparesPositivosENegativos.py) | - |
| [1067](https://judge.beecrowd.com/pt/problems/view/1067) | Números Ímpares | [ver](python/ex_1067_numerosImpares.py) | - |
| [1070](https://judge.beecrowd.com/pt/problems/view/1070) | Seis Números Ímpares | [ver](python/ex_1070_seisNumerosImpares.py) | - |
| [1071](https://judge.beecrowd.com/pt/problems/view/1071) | Soma de Ímpares Consecutivos I | [ver](python/ex_1071_somaDeImparesConsecutivosI.py) | - |
| [1072](https://judge.beecrowd.com/pt/problems/view/1072) | Intervalo 2 | [ver](python/ex_1072_intervalo2.py) | - |
| [1114](https://judge.beecrowd.com/pt/problems/view/1114) | Senha Fixa | [ver](python/ex_1114_senhaFixa.py) | - |
| [1134](https://judge.beecrowd.com/pt/problems/view/1134) | Tipo de Combustível | [ver](python/ex_1134_tipoDeCombustivel.py) | - |
| [1142](https://judge.beecrowd.com/pt/problems/view/1142) | PUM | [ver](python/ex_1142_pum.py) | - |
| [1564](https://judge.beecrowd.com/pt/problems/view/1564) | Vai Ter Copa? | [ver](python/ex_1564_vaiTerCopa.py) | - |
| [1933](https://judge.beecrowd.com/pt/problems/view/1933) | Tri-du | [ver](python/ex_1933_triDu.py) | - |
| [1962](https://judge.beecrowd.com/pt/problems/view/1962) | Há Muito, Muito Tempo Atrás | [ver](python/ex_1962_haMuitoMuitoTempoAtras.py) | - |
| [1963](https://judge.beecrowd.com/pt/problems/view/1963) | O Filme | [ver](python/ex_1963_oFilme.py) | - |
| [1985](https://judge.beecrowd.com/pt/problems/view/1985) | MacPRONALTS | [ver](python/ex_1985_macpronalts.py) | - |
| [2003](https://judge.beecrowd.com/pt/problems/view/2003) | Domingo de Manhã | [ver](python/ex_2003_domingoDeManha.py) | - |
| [2061](https://judge.beecrowd.com/pt/problems/view/2061) | As Abas de Péricles | [ver](python/ex_2061_asAbasDePericles.py) | - |
| [2235](https://judge.beecrowd.com/pt/problems/view/2235) | Andando no Tempo | [ver](python/ex_2235_andandoNoTempo.py) | - |
| [2310](https://judge.beecrowd.com/pt/problems/view/2310) | Voleibol | [ver](python/ex_2310_voleiBol.py) | - |
| [2582](https://judge.beecrowd.com/pt/problems/view/2582) | System of a Download | [ver](python/ex_2582_systemOfADownload.py) | - |
| [2763](https://judge.beecrowd.com/pt/problems/view/2763) | Entrada e Saída CPF | [ver](python/ex_2763_entradaESaidaCpf.py) | - |
| [2862](https://judge.beecrowd.com/pt/problems/view/2862) | Inseto! | [ver](python/ex_2862_inseto.py) | - |

## Autor

**Lázaro Gabriel** · [GitHub](https://github.com/Lazaro9850) · [LinkedIn](https://www.linkedin.com/in/l%C3%A1zaro-cardoso-8513a1369/)
