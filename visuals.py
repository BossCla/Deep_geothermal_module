"""Schémas conceptuels et fonds de tracé : aucune courbe de correction."""
import io
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.ticker import MultipleLocator

def schematic():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 292" role="img" aria-label="Coupe conceptuelle du doublet, non à l'échelle"><rect width="820" height="292" rx="12" fill="#f7f5ef"/><rect x="15" y="82" width="790" height="64" fill="#d5d9d4"/><rect x="15" y="146" width="790" height="45" fill="#e9d8bd"/><rect x="15" y="191" width="790" height="70" fill="#c68c56"/><path d="M15 82H805" stroke="#52776e" stroke-width="4"/><path d="M215 61V217L300 240" fill="none" stroke="#b34c37" stroke-width="7"/><path d="M610 61V217L525 240" fill="none" stroke="#2574a9" stroke-width="7"/><path d="M215 61H350 M470 61H610" stroke="#52636b" stroke-width="4" fill="none"/><rect x="350" y="34" width="120" height="54" rx="8" fill="#204d55"/><g font-family="Arial,sans-serif" font-size="15" fill="#24343b"><text x="30" y="110">Couverture</text><text x="30" y="175">Formations intermédiaires</text><text x="30" y="221" font-weight="bold">Rotliegend</text><text x="30" y="245">roche + saumure</text><text x="160" y="25" fill="#b34c37">Production</text><text x="565" y="25" fill="#2574a9">Réinjection</text><text x="410" y="56" text-anchor="middle" fill="white">Installation</text><text x="410" y="74" text-anchor="middle" fill="white">de surface</text><text x="410" y="280" text-anchor="middle" font-size="12">Schéma conceptuel, non à l'échelle — Hesse</text></g><path d="M215 130l-8 12h16z" fill="#b34c37"/><path d="M610 154l-8-12h16z" fill="#2574a9"/></svg>'''

def grid(kind):
    fig,ax=plt.subplots(figsize=(8,5.1),layout='constrained')
    fig.patch.set_facecolor('white'); ax.set_facecolor('#ffffff')
    if kind=='thermal':
        ax.set(xlim=(0,240),ylim=(3.2,0),xlabel='Température (°C)',ylabel='Profondeur (km)',title='Profils thermiques — à compléter')
        ax.xaxis.set_major_locator(MultipleLocator(20)); ax.xaxis.set_minor_locator(MultipleLocator(10)); ax.yaxis.set_major_locator(MultipleLocator(.5)); ax.yaxis.set_minor_locator(MultipleLocator(.1))
    elif kind=='sensitivity':
        ax.set(xlabel='Énergie récupérable (GWh) — choisir et annoter son échelle',title='Sensibilité — diagramme à construire',xlim=(0,10),ylim=(-.5,3.5)); ax.set_yticks(range(4),['Récupération','Épaisseur','Gradient','Porosité']); ax.set_xticks(range(11),['']*11); ax.invert_yaxis()
    else:
        ax.set(xlabel='Perméabilité (mD)',ylabel='Pression par puits (bar)',title='Hydraulique — à compléter',xscale='log',yscale='log',xlim=(10,1000),ylim=(1,1000))
    ax.grid(which='major',color='#b4c5cc',linewidth=.8); ax.grid(which='minor',color='#e5ebee',linewidth=.45)
    return fig

def blank_pdf():
    b=io.BytesIO()
    with PdfPages(b) as pdf:
        for kind in ('thermal','sensitivity','hydraulic'):
            fig=grid(kind); pdf.savefig(fig); plt.close(fig)
    return b.getvalue()
