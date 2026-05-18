import streamlit as st

# Configuração da página
st.set_page_config(page_title="Gerador de Rotina Saudável", page_icon="🍏", layout="centered")

# Título do Aplicativo
st.title("🏋️‍♂️ Gerador de Rotina: Exercícios & Alimentação")
st.write("Insira seus dados abaixo para gerar uma rotina personalizada.")

st.divider()

# Formulário de entrada do usuário
col1, col2 = st.columns(2)

with col1:
    idade = st.number_input("Sua Idade:", min_value=15, max_value=100, value=25, step=1)

with col2:
    peso = st.number_input("Seu Peso (kg):", min_value=30.0, max_value=200.0, value=70.0, step=0.5)

objetivo = st.selectbox("Qual é o seu objetivo principal?", ["Perda de Peso / Definição", "Ganho de Massa Muscular (Hipertrofia)", "Manutenção da Saúde / Condicionamento"])

# Botão para gerar a rotina
if st.button("Gerar Minha Rotina Personalizada", type="primary"):
    
    st.success("Rotina gerada com sucesso! Confira abaixo:")
    
    # ---------------- LÓGICA DE ALIMENTAÇÃO (Baseada no Peso e Objetivo) ----------------
    st.header("🍏 Planejamento Alimentar Sugerido")
    
    # Cálculo básico de água baseado no peso (35ml por kg)
    agua = (peso * 35) / 1000
    
    if objetivo == "Perda de Peso / Definição":
        calorias_foco = "Déficit Calórico (foco em proteínas e vegetais)"
        cafe = "Ovos mexidos, mamão com aveia e café sem açúcar."
        almoco = f"Grelhado (frango ou peixe), arroz integral, feijão e muita salada verde. (Porção moderada para quem pesa {peso}kg)"
        jantar = "Sopa de legumes com carne desfiada ou omelete com espinafre."
        lanche = "Iogurte desnatado com punhado de castanhas."
        
    elif objetivo == "Ganho de Massa Muscular (Hipertrofia)":
        calorias_foco = "Superávit Calórico (foco em carboidratos complexos e alta proteína)"
        cafe = "Vitamina de banana com leite, aveia e pasta de amendoim + 2 ovos cozidos."
        almoco = f"Patinho moído ou frango, porção generosa de arroz, feijão, purê de batata doce e brócolis."
        jantar = f"Macarrão integral com patinho ao molho de tomate ou frango grelhado. Refeição reforçada para o peso de {peso}kg."
        lanche = "Sanduíche de pão integral com atum ou frango desfiado."
        
    else: # Manutenção da Saúde
        calorias_foco = "Calorias de Equilíbrio (Nutrição balanceada)"
        cafe = "Pão integral com queijo branco, uma fruta (maçã ou banana) e café com leite."
        almoco = "Arroz, feijão, uma fonte de proteína magra, legumes cozidos e salada variada."
        jantar = "Prato similar ao almoço, mas em porções ligeiramente menores."
        lanche = "Uma fruta acompanhada de iogurte natural."

    # Exibindo os dados de alimentação organizados
    st.subheader(f"Foco Nutricional: {calorias_foco}")
    st.info(f"💧 **Meta de Hidratação:** Beber pelo menos **{agua:.2f} litros** de água por dia.")
    
    col_refeicao1, col_refeicao2 = st.columns(2)
    with col_refeicao1:
        st.markdown(f"**Café da Manhã:** {cafe}")
        st.markdown(f"**Almoço:** {almoco}")
    with col_refeicao2:
        st.markdown(f"**Lanche da Tarde:** {lanche}")
        st.markdown(f"**Jantar:** {jantar}")

    st.divider()

    # ---------------- LÓGICA DE EXERCÍCIOS (Baseada na Idade e Objetivo) ----------------
    st.header("💪 Cronograma de Exercícios Sugerido")
    
    # Adaptação do treino de acordo com a idade do usuário
    if idade < 40:
        intensidade = "Intensidade Moderada a Alta"
        descanso = "1 a 2 dias de descanso na semana."
        treino_forca = "Musculação com carga progressiva ou Calistenia avançada."
        cardio = "Corrida, HIIT ou ciclismo (30 a 45 minutos, 3x na semana)."
    elif 40 <= idade < 60:
        intensidade = "Intensidade Moderada (Foco em articulações e postura)"
        descanso = "2 a 3 dias de descanso na semana."
        treino_forca = "Musculação voltada para fortalecimento e resistência (foco em postura)."
        cardio = "Caminhada rápida, natação ou elíptico (30 a 40 minutos, 3x na semana)."
    else: # 60 anos ou mais
        intensidade = "Intensidade Leve a Moderada (Foco em longevidade e equilíbrio)"
        descanso = "3 dias de descanso na semana intercalados."
        treino_forca = "Exercícios com o peso do corpo, pilates, hidroginástica ou musculação adaptada com máquinas."
        cardio = "Caminhada em ritmo constante ou hidroginástica (20 a 30 minutos, 3x na semana)."

    # Exibindo os dados de treino organizados
    st.subheader(f"Foco do Treino para {idade} anos: {intensidade}")
    
    st.write(f"🏋️ **Exercício de Força:** {treino_forca}")
    st.write(f"🏃‍♂️ **Exercício Cardiovascular:** {cardio}")
    st.write(f"🛑 **Recuperação:** {descanso}")

st.sidebar.markdown("---")
st.sidebar.caption("Trabalho Acadêmico - Desenvolvido em Python com Streamlit.")