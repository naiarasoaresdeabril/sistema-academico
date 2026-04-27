# ============================================================
#  SISTEMA ACADÊMICO MULTIFUNCIONAL
#  Curso Técnico em Desenvolvimento de Sistemas
#  Unidade Curricular: Lógica de Programação
# ============================================================
#  Estrutura de dados: vetores paralelos (listas)
#  Controle de fluxo: while (menu) + for (processamento)
#  Extras implementados:
#    - Ordenar alunos por média (ordenação manual - bubble sort)
#    - Exportar relatório em formato texto
# ============================================================

# -----------------------------------------------------------
# VETORES PARALELOS – núcleo do sistema
# Cada índice i representa um aluno
# -----------------------------------------------------------
nomes      = []   # Nome do aluno
matriculas = []   # Matrícula numérica única
notas1     = []   # Nota da 1ª avaliação
notas2     = []   # Nota da 2ª avaliação
notas3     = []   # Nota da 3ª avaliação
medias     = []   # Média calculada automaticamente
situacoes  = []   # Situação: Aprovado / Recuperação / Reprovado

# -----------------------------------------------------------
# VARIÁVEIS DE ESTADO / CONTROLE
# -----------------------------------------------------------
MAX_ALUNOS       = 30        # Limite máximo de alunos
semestre_fechado = False     # Controla bloqueio de notas
usuario_logado   = ""        # Login simples (EXTRA)


# ===========================================================
# FUNÇÕES AUXILIARES
# ===========================================================

def calcular_media(n1, n2, n3):
    """Retorna a média aritmética simples das três notas."""
    return (n1 + n2 + n3) / 3


def calcular_situacao(media):
    """
    Retorna a situação com base na média:
      >= 7.0  → Aprovado
      >= 5.0  → Recuperação
      < 5.0   → Reprovado
    """
    if media >= 7.0:
        return "Aprovado"
    elif media >= 5.0:
        return "Recuperação"
    else:
        return "Reprovado"


def linha_separadora(char="-", tamanho=55):
    """Imprime uma linha decorativa no console."""
    print(char * tamanho)


def pausar():
    """Pausa a execução até o usuário pressionar Enter."""
    input("\nPressione Enter para continuar...")


def ler_float_valido(mensagem):
    """
    Lê um número float do usuário garantindo que esteja entre 0 e 10.
    Fica em loop até receber um valor válido.
    """
    while True:                          # while para validação
        try:
            valor = float(input(mensagem))
            if 0.0 <= valor <= 10.0:
                return valor
            else:
                print("  ✗ Nota inválida! Digite um valor entre 0.0 e 10.0.")
        except ValueError:
            print("  ✗ Entrada inválida! Digite apenas números.")


def ler_int_valido(mensagem):
    """
    Lê um número inteiro positivo do usuário.
    Fica em loop até receber um valor válido.
    """
    while True:                          # while para validação
        try:
            valor = int(input(mensagem))
            if valor > 0:
                return valor
            else:
                print("  ✗ Matrícula deve ser um número positivo.")
        except ValueError:
            print("  ✗ Entrada inválida! Digite apenas números inteiros.")


def buscar_por_nome(nome_busca):
    """
    Busca linear em vetor de nomes (case-insensitive).
    Retorna o índice do aluno ou -1 se não encontrado.
    """
    for i in range(len(nomes)):          # for para percorrer o vetor
        if nomes[i].lower() == nome_busca.lower():
            return i
    return -1


def buscar_por_matricula(mat_busca):
    """
    Busca linear em vetor de matrículas.
    Retorna o índice do aluno ou -1 se não encontrado.
    """
    for i in range(len(matriculas)):     # for para percorrer o vetor
        if matriculas[i] == mat_busca:
            return i
    return -1


def exibir_aluno(i):
    """Exibe os dados completos de um aluno pelo índice i."""
    print(f"\n  Matrícula : {matriculas[i]}")
    print(f"  Nome      : {nomes[i]}")
    print(f"  Nota 1    : {notas1[i]:.1f}")
    print(f"  Nota 2    : {notas2[i]:.1f}")
    print(f"  Nota 3    : {notas3[i]:.1f}")
    print(f"  Média     : {medias[i]:.2f}")
    print(f"  Situação  : {situacoes[i]}")


# ===========================================================
# MÓDULO 0 – LOGIN SIMPLES (EXTRA bônus)
# ===========================================================

def fazer_login():
    """
    Login simples: solicita nome de usuário (sem senha).
    O sistema só inicia após identificação.
    """
    global usuario_logado
    linha_separadora("=")
    print("   SISTEMA ACADÊMICO – LOGIN")
    linha_separadora("=")
    while True:                          # while até login válido
        nome = input("  Seu nome (operador): ").strip()
        if len(nome) >= 2:
            usuario_logado = nome
            print(f"\n  ✓ Bem-vindo(a), {usuario_logado}!\n")
            pausar()
            return
        else:
            print("  ✗ Nome muito curto. Tente novamente.")


# ===========================================================
# MÓDULO 1 – CADASTRO DE ALUNOS
# ===========================================================

def cadastrar_aluno():
    """
    Cadastra um novo aluno no sistema.
    Valida:
      - Limite máximo de 30 alunos
      - Nome único (sem duplicatas)
      - Matrícula única (sem duplicatas)
    Inicializa notas com -1 (indicando 'não lançadas').
    """
    linha_separadora("=")
    print("   CADASTRO DE ALUNO")
    linha_separadora("=")

    # Verificar limite máximo
    if len(nomes) >= MAX_ALUNOS:
        print(f"  ✗ Limite de {MAX_ALUNOS} alunos atingido. Não é possível cadastrar mais.")
        pausar()
        return

    # Leitura e validação do nome
    while True:                          # while até nome válido e único
        nome = input("  Nome do aluno: ").strip()
        if len(nome) < 2:
            print("  ✗ Nome muito curto.")
            continue
        if buscar_por_nome(nome) != -1:
            print("  ✗ Já existe um aluno com esse nome. Nomes devem ser únicos.")
            continue
        break  # Nome válido e único

    # Leitura e validação da matrícula
    while True:                          # while até matrícula válida e única
        mat = ler_int_valido("  Matrícula (número positivo): ")
        if buscar_por_matricula(mat) != -1:
            print("  ✗ Matrícula já cadastrada. Use um número diferente.")
            continue
        break  # Matrícula válida e única

    # Adicionar aluno nos vetores paralelos
    nomes.append(nome)
    matriculas.append(mat)
    notas1.append(-1.0)      # -1 indica "nota não lançada"
    notas2.append(-1.0)
    notas3.append(-1.0)
    medias.append(-1.0)
    situacoes.append("Sem notas")

    print(f"\n  ✓ Aluno '{nome}' (mat. {mat}) cadastrado com sucesso!")
    print(f"  Total de alunos: {len(nomes)}/{MAX_ALUNOS}")
    pausar()


# ===========================================================
# MÓDULO 2 – LANÇAMENTO E ALTERAÇÃO DE NOTAS
# ===========================================================

def lancar_notas():
    """
    Permite lançar ou alterar as três notas de um aluno.
    Bloqueia alterações se o semestre estiver fechado.
    Recalcula média e situação automaticamente.
    """
    linha_separadora("=")
    print("   LANÇAR / ALTERAR NOTAS")
    linha_separadora("=")

    # Verificar bloqueio de semestre fechado
    if semestre_fechado:
        print("  ✗ Semestre encerrado! Alteração de notas bloqueada.")
        pausar()
        return

    if len(nomes) == 0:
        print("  ✗ Nenhum aluno cadastrado.")
        pausar()
        return

    # Buscar aluno por nome ou matrícula
    print("  Buscar aluno por:")
    print("  [1] Nome")
    print("  [2] Matrícula")
    opcao = input("  Opção: ").strip()

    indice = -1
    if opcao == "1":
        nome_busca = input("  Nome: ").strip()
        indice = buscar_por_nome(nome_busca)
    elif opcao == "2":
        mat_busca = ler_int_valido("  Matrícula: ")
        indice = buscar_por_matricula(mat_busca)
    else:
        print("  ✗ Opção inválida.")
        pausar()
        return

    if indice == -1:
        print("  ✗ Aluno não encontrado.")
        pausar()
        return

    # Exibir notas atuais antes de alterar
    print(f"\n  Aluno: {nomes[indice]} | Matrícula: {matriculas[indice]}")
    if notas1[indice] == -1:
        print("  Notas atuais: Nenhuma nota lançada ainda.")
    else:
        print(f"  Notas atuais: N1={notas1[indice]:.1f}  N2={notas2[indice]:.1f}  N3={notas3[indice]:.1f}  Média={medias[indice]:.2f}")

    # Lançar/alterar as três notas com validação
    print("\n  Digite as novas notas (0.0 a 10.0):")
    n1 = ler_float_valido("  Nota 1: ")
    n2 = ler_float_valido("  Nota 2: ")
    n3 = ler_float_valido("  Nota 3: ")

    # Atualizar vetores paralelos
    notas1[indice] = n1
    notas2[indice] = n2
    notas3[indice] = n3

    # Recalcular média e situação automaticamente
    medias[indice]    = calcular_media(n1, n2, n3)
    situacoes[indice] = calcular_situacao(medias[indice])

    print(f"\n  ✓ Notas atualizadas! Média: {medias[indice]:.2f} → {situacoes[indice]}")
    pausar()


# ===========================================================
# MÓDULO 3 – LISTAGEM ESTRUTURADA
# ===========================================================

def listar_alunos():
    """
    Exibe relatório tabular formatado com todos os alunos,
    suas médias e situações.
    """
    linha_separadora("=")
    print("   LISTAGEM DE ALUNOS")
    linha_separadora("=")

    if len(nomes) == 0:
        print("  ✗ Nenhum aluno cadastrado no sistema.")
        pausar()
        return

    # Cabeçalho da tabela
    print(f"\n{'Matrícula':<12}{'Nome':<22}{'Nota1':>6}{'Nota2':>6}{'Nota3':>6}{'Média':>8}  {'Situação'}")
    linha_separadora("-", 70)

    # Percorrer todos os alunos com for
    for i in range(len(nomes)):          # for para processar o vetor
        mat  = str(matriculas[i])
        nome = nomes[i]
        if notas1[i] == -1:
            # Aluno sem notas lançadas
            print(f"{mat:<12}{nome:<22}{'--':>6}{'--':>6}{'--':>6}{'--':>8}  {'Sem notas'}")
        else:
            n1  = f"{notas1[i]:.1f}"
            n2  = f"{notas2[i]:.1f}"
            n3  = f"{notas3[i]:.1f}"
            med = f"{medias[i]:.2f}"
            sit = situacoes[i]
            print(f"{mat:<12}{nome:<22}{n1:>6}{n2:>6}{n3:>6}{med:>8}  {sit}")

    linha_separadora("-", 70)
    print(f"  Total de alunos: {len(nomes)}/{MAX_ALUNOS}")
    if semestre_fechado:
        print("  ⚠  SEMESTRE ENCERRADO – apenas consultas permitidas.")
    pausar()


# ===========================================================
# MÓDULO 4 – RELATÓRIOS ESTATÍSTICOS (ANALÍTICOS)
# ===========================================================

def relatorios_estatisticos():
    """
    Submenu de relatórios (EXTRA bônus).
    Calcula dinamicamente:
      - Média geral da turma
      - Maior e menor média
      - Desvio simples
      - Percentual e quantidade por situação
    Todos os cálculos usam variáveis acumuladoras e for.
    """
    while True:                          # while para o submenu
        linha_separadora("=")
        print("   RELATÓRIOS ESTATÍSTICOS – SUBMENU")
        linha_separadora("=")
        print("  [1] Resumo geral da turma")
        print("  [2] Ranking por situação")
        print("  [3] Exportar relatório em arquivo .txt  (EXTRA)")
        print("  [0] Voltar ao menu principal")
        linha_separadora("-")
        op = input("  Opção: ").strip()

        if op == "1":
            _resumo_geral()
        elif op == "2":
            _ranking_situacao()
        elif op == "3":
            exportar_relatorio()
        elif op == "0":
            break
        else:
            print("  ✗ Opção inválida.")
            pausar()


def _resumo_geral():
    """Exibe estatísticas gerais da turma."""
    linha_separadora("=")
    print("   RESUMO GERAL DA TURMA")
    linha_separadora("=")

    if len(nomes) == 0:
        print("  ✗ Nenhum aluno cadastrado.")
        pausar()
        return

    # Variáveis acumuladoras
    soma_medias  = 0.0
    maior_media  = -1.0
    menor_media  = 11.0
    alunos_com_notas = 0

    # for para percorrer todos os alunos e acumular valores
    for i in range(len(nomes)):
        if medias[i] >= 0:               # Ignorar alunos sem notas
            soma_medias      += medias[i]
            alunos_com_notas += 1
            if medias[i] > maior_media:
                maior_media = medias[i]
            if medias[i] < menor_media:
                menor_media = medias[i]

    if alunos_com_notas == 0:
        print("  ✗ Nenhum aluno possui notas lançadas ainda.")
        pausar()
        return

    media_geral   = soma_medias / alunos_com_notas
    desvio_simples = maior_media - menor_media

    print(f"\n  Alunos com notas : {alunos_com_notas}")
    print(f"  Média geral      : {media_geral:.2f}")
    print(f"  Maior média      : {maior_media:.2f}")
    print(f"  Menor média      : {menor_media:.2f}")
    print(f"  Desvio simples   : {desvio_simples:.2f}  (maior - menor)")
    pausar()


def _ranking_situacao():
    """Exibe quantidade e percentual de alunos por situação."""
    linha_separadora("=")
    print("   RANKING POR SITUAÇÃO")
    linha_separadora("=")

    if len(nomes) == 0:
        print("  ✗ Nenhum aluno cadastrado.")
        pausar()
        return

    # Variáveis acumuladoras por situação
    qtd_aprovado     = 0
    qtd_recuperacao  = 0
    qtd_reprovado    = 0
    qtd_sem_notas    = 0

    # for para contar situações
    for i in range(len(situacoes)):
        if situacoes[i] == "Aprovado":
            qtd_aprovado    += 1
        elif situacoes[i] == "Recuperação":
            qtd_recuperacao += 1
        elif situacoes[i] == "Reprovado":
            qtd_reprovado   += 1
        else:
            qtd_sem_notas   += 1

    total = len(nomes)

    def pct(qtd):
        """Calcula percentual em relação ao total de alunos."""
        return (qtd / total * 100) if total > 0 else 0.0

    print(f"\n  {'Situação':<15} {'Qtd':>5}  {'Percentual':>10}")
    linha_separadora("-", 36)
    print(f"  {'Aprovado':<15} {qtd_aprovado:>5}  {pct(qtd_aprovado):>9.1f}%")
    print(f"  {'Recuperação':<15} {qtd_recuperacao:>5}  {pct(qtd_recuperacao):>9.1f}%")
    print(f"  {'Reprovado':<15} {qtd_reprovado:>5}  {pct(qtd_reprovado):>9.1f}%")
    print(f"  {'Sem notas':<15} {qtd_sem_notas:>5}  {pct(qtd_sem_notas):>9.1f}%")
    linha_separadora("-", 36)
    print(f"  {'TOTAL':<15} {total:>5}  {'100.0%':>10}")

    # Percentual de aprovação (apenas entre quem tem notas)
    com_notas = qtd_aprovado + qtd_recuperacao + qtd_reprovado
    if com_notas > 0:
        pct_aprov = qtd_aprovado / com_notas * 100
        print(f"\n  Percentual de aprovação (entre avaliados): {pct_aprov:.1f}%")
    pausar()


# ===========================================================
# MÓDULO 5 – BUSCA AVANÇADA
# ===========================================================

def buscar_aluno():
    """
    Busca avançada por nome OU matrícula.
    Exibe todas as informações do aluno encontrado.
    """
    linha_separadora("=")
    print("   BUSCAR ALUNO")
    linha_separadora("=")

    if len(nomes) == 0:
        print("  ✗ Nenhum aluno cadastrado.")
        pausar()
        return

    print("  Buscar por:")
    print("  [1] Nome")
    print("  [2] Matrícula")
    opcao = input("  Opção: ").strip()

    indice = -1
    if opcao == "1":
        nome_busca = input("  Nome: ").strip()
        indice = buscar_por_nome(nome_busca)
    elif opcao == "2":
        mat_busca = ler_int_valido("  Matrícula: ")
        indice = buscar_por_matricula(mat_busca)
    else:
        print("  ✗ Opção inválida.")
        pausar()
        return

    if indice == -1:
        print("\n  ✗ Aluno não encontrado no sistema.")
    else:
        print("\n  ✓ Aluno encontrado:")
        linha_separadora("-")
        exibir_aluno(indice)
        linha_separadora("-")
    pausar()


# ===========================================================
# MÓDULO 6 – SIMULAÇÃO DE FECHAMENTO DE SEMESTRE
# ===========================================================

def fechar_semestre():
    """
    Simula o fechamento do semestre letivo.
    - Bloqueia toda alteração de notas
    - Gera relatório final automático
    - Exige confirmação dupla do usuário
    - Após fechado, apenas consultas são permitidas
    """
    global semestre_fechado
    linha_separadora("=")
    print("   FECHAMENTO DE SEMESTRE")
    linha_separadora("=")

    if semestre_fechado:
        print("  ✗ O semestre já foi encerrado.")
        print("  ℹ  Apenas consultas são permitidas a partir de agora.")
        pausar()
        return

    if len(nomes) == 0:
        print("  ✗ Nenhum aluno cadastrado. Cadastre alunos antes de fechar o semestre.")
        pausar()
        return

    # Verificar se algum aluno ainda não tem notas
    sem_notas = 0
    for i in range(len(nomes)):          # for para verificar pendências
        if notas1[i] == -1:
            sem_notas += 1

    if sem_notas > 0:
        print(f"  ⚠  ATENÇÃO: {sem_notas} aluno(s) ainda sem notas lançadas!")
        continuar = input("  Deseja prosseguir mesmo assim? (s/n): ").strip().lower()
        if continuar != "s":
            print("  ✗ Fechamento cancelado.")
            pausar()
            return

    # Confirmação dupla (segurança – ação irreversível)
    print("\n  ⚠  ATENÇÃO: Esta ação é IRREVERSÍVEL!")
    print("  Após o fechamento, NENHUMA nota poderá ser alterada.")
    confirmacao = input("  Confirma o fechamento do semestre? (CONFIRMAR): ").strip()
    if confirmacao != "CONFIRMAR":
        print("  ✗ Fechamento cancelado. Digite exatamente CONFIRMAR para prosseguir.")
        pausar()
        return

    # Efetuar fechamento
    semestre_fechado = True
    print("\n  ✓ Semestre encerrado com sucesso!")
    print("  Gerando relatório final...\n")

    # Relatório final automático
    _relatorio_final()
    pausar()


def _relatorio_final():
    """Exibe o relatório final após o fechamento do semestre."""
    linha_separadora("=")
    print("   RELATÓRIO FINAL DO SEMESTRE")
    linha_separadora("=")

    # Cabeçalho
    print(f"\n  Operador: {usuario_logado}")
    print(f"  Total de alunos: {len(nomes)}")
    linha_separadora("-")

    # Variáveis acumuladoras para estatísticas
    soma   = 0.0
    maior  = -1.0
    menor  = 11.0
    qtd_ap = qtd_rec = qtd_rep = qtd_sn = 0

    # for para processar todos os alunos
    for i in range(len(nomes)):
        sit = situacoes[i]
        if sit == "Aprovado":      qtd_ap  += 1
        elif sit == "Recuperação": qtd_rec += 1
        elif sit == "Reprovado":   qtd_rep += 1
        else:                      qtd_sn  += 1

        if medias[i] >= 0:
            soma += medias[i]
            if medias[i] > maior: maior = medias[i]
            if medias[i] < menor: menor = medias[i]

    avaliados = qtd_ap + qtd_rec + qtd_rep
    if avaliados > 0:
        media_g = soma / avaliados
        print(f"\n  Média geral da turma : {media_g:.2f}")
        print(f"  Maior média          : {maior:.2f}")
        print(f"  Menor média          : {menor:.2f}")
        print(f"  Desvio simples       : {maior - menor:.2f}")
    print(f"\n  Aprovados    : {qtd_ap}")
    print(f"  Recuperação  : {qtd_rec}")
    print(f"  Reprovados   : {qtd_rep}")
    print(f"  Sem notas    : {qtd_sn}")
    if avaliados > 0:
        print(f"\n  Taxa de aprovação    : {qtd_ap/avaliados*100:.1f}%")
    linha_separadora("=")


# ===========================================================
# EXTRA 1 – ORDENAÇÃO MANUAL POR MÉDIA (BUBBLE SORT)
# ===========================================================

def ordenar_por_media():
    """
    Ordena todos os vetores paralelos por média (decrescente)
    usando o algoritmo Bubble Sort implementado manualmente.
    Troca elementos em TODOS os vetores para manter o sincronismo.
    """
    n = len(nomes)
    if n == 0:
        print("  ✗ Nenhum aluno para ordenar.")
        pausar()
        return

    # Bubble Sort – dois for aninhados
    for i in range(n - 1):                      # for externo (passagens)
        for j in range(n - 1 - i):              # for interno (comparações)
            # Ordenar decrescente: maior média primeiro
            # Alunos sem notas (-1) vão para o final
            m_j   = medias[j]   if medias[j]   >= 0 else -999
            m_j1  = medias[j+1] if medias[j+1] >= 0 else -999

            if m_j < m_j1:
                # Trocar em TODOS os vetores paralelos simultaneamente
                nomes[j],      nomes[j+1]      = nomes[j+1],      nomes[j]
                matriculas[j], matriculas[j+1] = matriculas[j+1], matriculas[j]
                notas1[j],     notas1[j+1]     = notas1[j+1],     notas1[j]
                notas2[j],     notas2[j+1]     = notas2[j+1],     notas2[j]
                notas3[j],     notas3[j+1]     = notas3[j+1],     notas3[j]
                medias[j],     medias[j+1]     = medias[j+1],     medias[j]
                situacoes[j],  situacoes[j+1]  = situacoes[j+1],  situacoes[j]

    print("  ✓ Alunos reordenados por média (maior → menor).")
    pausar()
    listar_alunos()


# ===========================================================
# EXTRA 2 – EXPORTAR RELATÓRIO EM ARQUIVO .TXT
# ===========================================================

def exportar_relatorio():
    """
    Gera um arquivo de texto (relatorio_academico.txt) com
    todos os dados da turma e estatísticas.
    Simula exportação de relatório real.
    """
    nome_arquivo = "relatorio_academico.txt"

    # Montar conteúdo do relatório
    linhas = []
    linhas.append("=" * 60)
    linhas.append("   RELATÓRIO ACADÊMICO – SISTEMA DE GESTÃO")
    linhas.append("=" * 60)
    linhas.append(f"  Operador  : {usuario_logado}")
    linhas.append(f"  Status    : {'SEMESTRE FECHADO' if semestre_fechado else 'Semestre em andamento'}")
    linhas.append(f"  Alunos    : {len(nomes)}/{MAX_ALUNOS}")
    linhas.append("-" * 60)
    linhas.append(f"{'Matrícula':<12}{'Nome':<22}{'Média':>8}  {'Situação'}")
    linhas.append("-" * 60)

    # for para listar cada aluno
    soma = 0.0
    maior = -1.0
    menor = 11.0
    qtd_ap = qtd_rec = qtd_rep = qtd_sn = 0

    for i in range(len(nomes)):
        if medias[i] >= 0:
            med_str = f"{medias[i]:.2f}"
            soma += medias[i]
            if medias[i] > maior: maior = medias[i]
            if medias[i] < menor: menor = medias[i]
        else:
            med_str = "--"

        sit = situacoes[i]
        if sit == "Aprovado":      qtd_ap  += 1
        elif sit == "Recuperação": qtd_rec += 1
        elif sit == "Reprovado":   qtd_rep += 1
        else:                      qtd_sn  += 1

        linhas.append(f"{str(matriculas[i]):<12}{nomes[i]:<22}{med_str:>8}  {sit}")

    linhas.append("-" * 60)
    linhas.append("\n  ESTATÍSTICAS:")

    avaliados = qtd_ap + qtd_rec + qtd_rep
    if avaliados > 0:
        linhas.append(f"  Média geral     : {soma/avaliados:.2f}")
        linhas.append(f"  Maior média     : {maior:.2f}")
        linhas.append(f"  Menor média     : {menor:.2f}")
        linhas.append(f"  Desvio simples  : {maior - menor:.2f}")

    linhas.append(f"  Aprovados       : {qtd_ap}")
    linhas.append(f"  Recuperação     : {qtd_rec}")
    linhas.append(f"  Reprovados      : {qtd_rep}")
    linhas.append(f"  Sem notas       : {qtd_sn}")
    if avaliados > 0:
        linhas.append(f"  Taxa aprovação  : {qtd_ap/avaliados*100:.1f}%")

    linhas.append("=" * 60)

    # Escrever no arquivo
    try:
        with open(nome_arquivo, "w", encoding="utf-8") as arq:
            arq.write("\n".join(linhas))
        print(f"\n  ✓ Relatório exportado com sucesso: '{nome_arquivo}'")
    except Exception as e:
        print(f"\n  ✗ Erro ao exportar: {e}")
    pausar()


# ===========================================================
# MENU PRINCIPAL
# ===========================================================

def exibir_menu():
    """Exibe o menu principal do sistema."""
    linha_separadora("=")
    status = "🔒 FECHADO" if semestre_fechado else "🟢 Aberto"
    print(f"   SISTEMA ACADÊMICO  |  Operador: {usuario_logado}  |  Semestre: {status}")
    linha_separadora("=")
    print("  [1] Cadastrar alunos")
    print("  [2] Lançar / alterar notas")
    print("  [3] Listar alunos e situação")
    print("  [4] Relatórios estatísticos")
    print("  [5] Buscar aluno")
    print("  [6] Simular fechamento do semestre")
    print("  [7] Ordenar por média  (EXTRA)")
    print("  [0] Sair")
    linha_separadora("-")


def main():
    """
    Ponto de entrada do sistema.
    Controle principal via while – o sistema só encerra
    quando o usuário escolhe 0 e confirma a saída.
    """
    # Login obrigatório antes de usar o sistema
    fazer_login()

    rodando = True           # variável de controle de estado do loop

    while rodando:           # while principal – núcleo do sistema
        exibir_menu()
        opcao = input("  Sua escolha: ").strip()

        if opcao == "1":
            cadastrar_aluno()
        elif opcao == "2":
            lancar_notas()
        elif opcao == "3":
            listar_alunos()
        elif opcao == "4":
            relatorios_estatisticos()
        elif opcao == "5":
            buscar_aluno()
        elif opcao == "6":
            fechar_semestre()
        elif opcao == "7":
            ordenar_por_media()
        elif opcao == "0":
            # Confirmação antes de sair
            conf = input("\n  Deseja realmente sair? (s/n): ").strip().lower()
            if conf == "s":
                rodando = False   # Altera estado para encerrar o while
                linha_separadora("=")
                print(f"   Até logo, {usuario_logado}! Sistema encerrado.")
                linha_separadora("=")
        else:
            print("  ✗ Opção inválida! Escolha entre 0 e 7.")
            pausar()


# Ponto de entrada padrão Python
if __name__ == "__main__":
    main()