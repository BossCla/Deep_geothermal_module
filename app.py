from pathlib import Path
import streamlit as st
import matplotlib.pyplot as plt
from model import answers, feedback
from visuals import schematic, grid, blank_pdf
import hmac

if not st.session_state.get("authenticated", False):

    st.title("🔒 Accès réservé – Géothermie M1")
    st.info("Saisissez le mot de passe communiqué en cours.")

    with st.form("login"):
        password = st.text_input(
            "Mot de passe",
            type="password"
        )
        submitted = st.form_submit_button("Connexion")

    if submitted:
        if hmac.compare_digest(password, st.secrets["password"]):
            st.session_state["authenticated"] = True
            st.rerun()
        else:
            st.error("Mot de passe incorrect.")

    st.stop()

ROOT=Path(__file__).parent
st.set_page_config(page_title='Deep Geothermal Lab | M1',page_icon='🌋',layout='wide')
st.markdown('''<style>
[data-testid="stSidebar"] {background:#e8f0ed;}
[data-testid="stSidebar"] p,[data-testid="stSidebar"] label,[data-testid="stSidebar"] span {color:#203c42;}
.block-container {max-width:1160px;padding-top:2rem;}
.lab-kicker {font-size:.77rem;letter-spacing:.15em;font-weight:700;color:#487f75;text-transform:uppercase;}
.lab-step {border-left:5px solid #ba7946;padding:.3rem 1rem;margin:1rem 0;background:#f4eee5;color:#2e4147;border-radius:4px;}
.lab-status {padding:.6rem .8rem;border-radius:6px;border-left:4px solid;margin-bottom:.6rem;font-weight:600;}
.lab-status.green {background:#e3f2e8;color:#175b37;border-color:#22884b;}
.lab-status.amber {background:#fff1d2;color:#74500a;border-color:#c28719;}
.lab-status.red {background:#fce5e3;color:#8a2728;border-color:#c53b3e;}
.lab-status.invalid {background:#f0e8fa;color:#60408d;border-color:#865bb2;}
</style>''',unsafe_allow_html=True)

PAGES=['00 · Mission','01 · Thermique','02 · Heat in Place','03 · Incertitudes','04 · Doublet','05 · Demande et lithium','06 · Bibliographie et rendu']
# Changement de page sans perdre les champs : état séparé de celui des widgets.
if 'saved' not in st.session_state: st.session_state.saved={}
if 'checks' not in st.session_state: st.session_state.checks={}
T=answers()
DISCRETE={'max_doublets','n_energy','n_peak'}

DATA=[('Géométrie','Surface', '25 km²'),('Géométrie','Épaisseur nette','150 m'),('Géométrie','Profondeur centrale','3 000 m'),('Thermique','Température de surface / gradient','12 °C / 50 K/km'),('Thermique','Conductivité thermique','2,5 W/(m·K)'),('Roche','Densité / chaleur massique','2 650 kg/m³ / 850 J/(kg·K)'),('Saumure','Densité / chaleur massique','1 080 kg/m³ / 3 800 J/(kg·K)'),('Réservoir','Porosité / perméabilité','12 % / 100 mD'),('Réservoir','Viscosité dynamique','0,00035 Pa·s'),('Exploitation','Tref / Tinj','70 °C / 70 °C'),('Exploitation','Débit volumique','80 L/s'),('Exploitation','Récupération / durée / fonctionnement','10 % / 30 ans / 8 000 h/an'),('Hydraulique','Rayons re / rw / rendement pompe','500 m / 0,10 m / 75 %'),('Chaleur','Rendement distribution','90 %'),('Lithium','Concentration / récupération DLE','180 mg/L / 80 %')]

def checks(group,fields):
    st.markdown('#### Vérification de vos résultats')
    st.caption('Saisir uniquement les valeurs numériques dans les unités demandées. Virgule décimale et notation scientifique acceptées (ex. 1,23e9). Les champs peuvent rester vides.')
    with st.form('form_'+group):
        vals={}
        cols=st.columns(2)
        for i,(key,label,unit) in enumerate(fields):
            with cols[i%2]:
                vals[key]=st.text_input(f'{label} [{unit}]',value=st.session_state.saved.get(key,''),key='widget_'+key,placeholder='Votre résultat')
        submit=st.form_submit_button('Vérifier mes résultats',type='primary')
    if submit:
        st.session_state.saved.update(vals)
        for key,val in vals.items(): st.session_state.checks[key]=feedback(val,T[key],key in DISCRETE)
    results=st.session_state.checks
    messages={'green':'✓ Cohérent','amber':'! Proche — revoir les arrondis et la démarche','red':'✕ À revoir — vérifier les unités et le calcul','invalid':'? Format numérique non reconnu'}
    if any(results.get(k) in messages for k,_,_ in fields):
        st.caption('Retour sur les dernières valeurs validées, pas sur les modifications non soumises.')
        c=st.columns(2)
        for i,(key,label,_) in enumerate(fields):
            state=results.get(key)
            if state in messages:
                with c[i%2]: st.markdown(f'<div class="lab-status {state}">{label} · {messages[state]}</div>',unsafe_allow_html=True)

def blank(kind):
    with st.expander('Fond de tracé vierge (facultatif)'):
        f=grid(kind); st.pyplot(f,use_container_width=True); plt.close(f)
        st.caption('Aucune courbe calculée. Tracez vous-même les points, les courbes et les légendes sur papier ou dans votre outil de choix.')

def task(text):
    st.markdown(f'<div class="lab-step"><b>Mission</b> — {text}</div>',unsafe_allow_html=True)

def data():
    st.table([{'Famille':fam,'Paramètre':name,'Valeur':v} for fam,name,v in DATA])
    st.caption('Conversions : 1 mD = 9,869 × 10⁻¹⁶ m² ; 1 GWh = 3,6 × 10¹² J ; 1 TWh = 1 000 GWh ; 1 an = 8 760 h ; 1 L/s = 0,001 m³/s.')

st.sidebar.markdown('### DEEP GEOTHERMAL LAB\nM1 · Hesse · Rotliegend')
page=st.sidebar.radio('Étapes du TD',PAGES)
st.sidebar.divider()
st.sidebar.download_button('Sujet original du TD (PDF)',(ROOT/'sujet_TD.pdf').read_bytes(),file_name='TD_Hesse_non_note.pdf',mime='application/pdf')
@st.cache_data
def grids(): return blank_pdf()
st.sidebar.download_button('Grilles de tracé vierges (PDF)',grids(),file_name='grilles_TD_Hesse.pdf',mime='application/pdf')
st.sidebar.caption('Autocorrection indicative · aucun barème. Les saisies sont conservées dans cette session uniquement. Validez avant de changer de page.')
with st.sidebar.expander('Légende des retours'):
    st.markdown('🟢 Cohérent : ≤ 3 %\n\n🟠 Proche : > 3 % et ≤ 15 %\n\n🔴 À revoir : > 15 %\n\nLes nombres de doublets doivent être des entiers exacts.')

st.markdown('<div class="lab-kicker">Géothermie profonde · travail en autonomie</div>',unsafe_allow_html=True)
st.title(page.split(' · ',1)[1])
if page!=PAGES[0]:
    with st.expander('Données du scénario central — fiche de référence'): data()

if page==PAGES[0]:
    st.subheader('Votre mission : évaluer un prospect du Hessisches Ried')
    st.image(schematic(),use_container_width=True)
    st.markdown('Vous êtes un bureau d’études. Le prospect fictif Groß-Gerau–Darmstadt vise un réservoir permien de type Rotliegend. La chaleur est destinée à un réseau local et une valorisation du lithium est envisagée. Les données numériques ne sont ni des mesures du prospect ni des données propriétaires de Vulcan.')
    st.info('TD non noté, individuel ou en groupe de 2 à 4. Rendu PDF obligatoire sur Moodle : calculs détaillés, graphiques, sources, conclusion. Les calculs et les tracés restent à votre charge.')
    st.markdown('#### Les étapes du raisonnement')
    a,b,c,d=st.columns(4)
    for col,name,txt in [(a,'01 · Température','Contexte thermique'),(b,'02–03 · Stock','Ressource et incertitudes'),(c,'04 · Doublet','Débit et hydraulique'),(d,'05–06 · Décision','Demande et documentation')]:
        with col: st.markdown(f'**{name}**\n\n{txt}')
    st.markdown('#### Données de départ'); data()
    st.caption('Les modules suivent les six exercices du sujet original. Le retour coloré valide une valeur, jamais un raisonnement ni la qualité d’une courbe.')
elif page==PAGES[1]:
    task('Construire les trois profils thermiques (30, 50, 65 K/km), estimer le flux conductif central et discuter la validité d’un gradient constant.')
    blank('thermal')
    checks('thermal',[(f't_{g}_{z}',f'T à {z} km · G = {g} K/km','°C') for g in (30,50,65) for z in (1,2,3)]+[('flux','Flux conductif central','mW/m²')])
    st.markdown('**À interpréter dans le rendu :** confrontez votre profil aux données HLNUG et discutez deux raisons de s’écarter d’un gradient constant.')
elif page==PAGES[2]:
    task('Établir le bilan volumétrique et thermique de la roche et de la saumure. Comparer les stocks au-dessus de 70 °C et de 12 °C.')
    st.markdown('''<svg viewBox="0 0 640 174" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:690px"><rect x="12" y="10" width="230" height="146" rx="8" fill="#d5b18a"/><g fill="#327ca5"><ellipse cx="57" cy="41" rx="19" ry="9"/><ellipse cx="166" cy="58" rx="21" ry="8"/><ellipse cx="100" cy="113" rx="22" ry="11"/><ellipse cx="206" cy="122" rx="12" ry="7"/></g><path d="M242 83H285" stroke="#718a8d" stroke-width="3"/><rect x="288" y="14" width="330" height="62" rx="8" fill="#ead4bb"/><rect x="288" y="93" width="330" height="62" rx="8" fill="#d9ebf5"/><g font-family="Arial" font-size="17" fill="#23383d"><text x="304" y="38" font-weight="bold">Matrice rocheuse</text><text x="304" y="61">Volume solide · propriétés thermiques</text><text x="304" y="117" font-weight="bold">Saumure dans les pores</text><text x="304" y="140">Volume poreux · propriétés thermiques</text></g></svg>''',unsafe_allow_html=True)
    st.caption('Schéma conceptuel : la surface bleue ne représente pas la porosité réelle.')
    checks('hip',[('volume','Volume total','m³'),('v_rock','Volume de roche','m³'),('v_fluid','Volume de saumure','m³'),('cv_rock','Capacité volumique roche','J/(m³·K)'),('cv_fluid','Capacité volumique saumure','J/(m³·K)'),('cv_mix','Capacité volumique effective','J/(m³·K)'),('hip_rock','Stock roche','GWh'),('hip_fluid','Stock saumure','GWh'),('hip_j','Stock total','J'),('hip_gwh','Stock total','GWh'),('hip_twh','Stock total','TWh'),('fluid_pct','Part du stock dans le fluide','%'),('hip_12','Stock total si Tref = 12 °C','GWh')])
    st.markdown('**À interpréter :** pourquoi le choix de la température de référence modifie-t-il le potentiel valorisable ?')
elif page==PAGES[3]:
    task('Évaluer la ressource récupérable et les puissances équivalentes. Construire une analyse de sensibilité, puis comparer deux scénarios combinés.')
    st.table([{'Paramètre':'Facteur de récupération','Bas':'5 %','Central':'10 %','Haut':'20 %'},{'Paramètre':'Épaisseur nette','Bas':'75 m','Central':'150 m','Haut':'225 m'},{'Paramètre':'Gradient','Bas':'40 K/km','Central':'50 K/km','Haut':'60 K/km'},{'Paramètre':'Porosité','Bas':'5 %','Central':'12 %','Haut':'20 %'}])
    st.caption('Pour la sensibilité univariée, ne modifier qu’un paramètre à la fois. Pour les deux scénarios combinés, utiliser simultanément toutes les valeurs basses ou toutes les valeurs hautes.')
    blank('sensitivity')
    fields=[('rec','Énergie récupérable centrale','GWh'),('p_avg','Puissance moyenne annuelle sur 30 ans','MW'),('p_run','Puissance pendant fonctionnement','MW')]
    for key,label in [('recovery','Récupération'),('h','Épaisseur'),('gradient','Gradient'),('phi','Porosité')]:
        fields.extend([(key+'_low',label+' · bas','GWh'),(key+'_high',label+' · haut','GWh')])
    checks('sensitivity',fields+[('pess','Scénario pessimiste','GWh'),('opt','Scénario optimiste','GWh')])
    st.markdown('**À interpréter :** classez les paramètres par influence sur les plages proposées. Ces bornes représentent-elles une distribution de probabilité ?')
elif page==PAGES[4]:
    task('Estimer la puissance d’un doublet, la production annuelle et les besoins électriques de pompage pour trois perméabilités. Tester la cohérence avec la ressource régionale.')
    st.image(schematic(),use_container_width=True)
    blank('hydraulic')
    fields=[('mass_flow','Débit massique','kg/s'),('p_th','Puissance thermique brute','MW'),('e_gross','Énergie annuelle brute','GWh/an'),('e_del','Chaleur annuelle livrée','GWh/an'),('p_del','Puissance livrée','MW')]
    for k in (20,100,500): fields.extend([(f'dp_{k}',f'Perte de pression par puits · {k} mD','bar'),(f'pump_{k}',f'Puissance électrique de pompage · {k} mD','MW')])
    checks('doublet',fields+[('pump_ratio','Rapport pompage / puissance thermique brute','%'),('life_energy','Énergie brute sur 30 ans par doublet','GWh'),('max_doublets','Plafond théorique de doublets complets','nombre')])
    st.markdown('**À interpréter :** comparez énergie thermique et énergie électrique sans les confondre. Identifiez les limites du modèle radial et du bilan volumétrique régional.')
elif page==PAGES[5]:
    task('Confronter la production aux besoins territoriaux et évaluer les flux théoriques de lithium.')
    a,b=st.columns(2); a.metric('Demande annuelle','200 GWh'); b.metric('Pic de demande','65 MW')
    st.caption('Demande fictive ; masses molaires Li = 6,94 g/mol et LiOH·H₂O = 41,96 g/mol. Bonus DLE : 5 kWh électriques/kg Li extrait.')
    checks('demand',[('coverage','Couverture annuelle nominale (ratio non plafonné)','%'),('n_energy','Nombre minimal de doublets pour l’énergie','nombre'),('n_peak','Nombre minimal de doublets pour le pic','nombre'),('brine','Volume de saumure annuel','m³/an'),('li_diss','Lithium dissous','t/an'),('li_ext','Lithium extrait','t/an'),('lioh','Équivalent LiOH·H₂O théorique','t/an'),('dle_e','Bonus : consommation électrique DLE','GWh/an')])
    st.markdown('**À interpréter :** la couverture annuelle garantit-elle la satisfaction de la demande à tout instant ? Ces flux de lithium constituent-ils des réserves ?')
else:
    task('Confronter vos hypothèses à la littérature et formuler une recommandation argumentée.')
    st.markdown('Consulter au moins trois sources, dont une institution géologique et un article scientifique. Pour chaque valeur : référence, année, localisation, profondeur, unité et nature de la donnée (mesure, modèle ou objectif annoncé).')
    st.markdown('''- [HLNUG – Géothermie profonde](https://www.hlnug.de/themen/geologie/erdwaerme-geothermie/tiefe-geothermie) et [Hessen 3D](https://www.hlnug.de/?id=7812) : contexte et température.
- [GeotIS](https://www.geotis.de/) : données géothermiques et cartes de température.
- [USGS – méthode volumétrique](https://pubs.usgs.gov/of/2008/1296/) : facteur de récupération et limites.
- [Vulcan Energy](https://v-er.eu/) : distinguer sites de production et de transformation ; identifier des objectifs industriels annoncés.
- Rechercher un article scientifique sur la concentration en lithium ou la perméabilité dans le fossé rhénan.''')
    st.subheader('Votre rendu PDF sur Moodle')
    st.markdown('Un PDF par groupe, 10 pages maximum hors annexes. Pas de note. Les calculs manuscrits et graphiques scannés sont acceptés.')
    items=['Noms des participants','Calculs détaillés et unités','Trois profils thermiques et diagramme de sensibilité construits par le groupe','Analyse hydraulique et comparaison des perméabilités','Évaluation des besoins et du lithium','Références bibliographiques contextualisées','Conclusion (10–15 lignes) : décision, trois données prioritaires et deux risques']
    for i,item in enumerate(items): st.checkbox(item,key='checklist_'+str(i))
    st.warning('L’application ne produit pas votre compte rendu et ne transmet aucune donnée à Moodle. Assemblez vous-même les calculs, les figures et la synthèse dans un PDF.')
