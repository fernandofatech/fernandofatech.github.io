#!/usr/bin/env python3
"""Escreve src/index.md, src/en/index.md e src/es/index.md a partir de projetos.json.

    python3 site/tools/montar_paginas.py && python3 site/gen.py

Projeto novo: acrescente em projetos.json (imagem 800x500 em src/img/cards/<img>.jpg e .webp) e rode de novo.
Os textos fixos da página (topo, números, chamada final) estão em TXT, abaixo.
"""
import html
import json
import os

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = ('pt', 'en', 'es')

SETA = ('<svg class="ic" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>')
CHECK = ('<svg class="ic" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.5" '
         'stroke-linecap="round"><path d="M20 6 9 17l-5-5"/></svg>')
GH = ('<svg class="ic" viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M12 .5a11.5 11.5 0 0 0-3.6 '
      '22.4c.6.1.8-.3.8-.6v-2c-3.2.7-3.9-1.5-3.9-1.5-.5-1.3-1.3-1.7-1.3-1.7-1-.7.1-.7.1-.7 1.2.1 1.8 1.2 1.8 1.2 1 1.8 2.8 '
      '1.3 3.5 1 .1-.8.4-1.3.7-1.6-2.6-.3-5.3-1.3-5.3-5.7 0-1.3.5-2.3 1.2-3.1-.1-.3-.5-1.5.1-3.1 0 0 1-.3 3.2 1.2a11 11 0 0 1 '
      '5.8 0c2.2-1.5 3.2-1.2 3.2-1.2.6 1.6.2 2.8.1 3.1.8.8 1.2 1.8 1.2 3.1 0 4.4-2.7 5.4-5.3 5.7.4.4.8 1.1.8 2.2v3.3c0 .3.2.7.8.6A11.5 '
      '11.5 0 0 0 12 .5z"/></svg>')
ESCUDO = ('<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
          'stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>')

STATUS = {
    'teste': ('teste', {'pt': 'Em teste', 'en': 'In testing', 'es': 'En prueba'}),
    'testado': ('ok', {'pt': 'Testado no rádio', 'en': 'Tested on the radio', 'es': 'Probado en el radio'}),
    'ativo': ('ok', {'pt': 'Ativo', 'en': 'Active', 'es': 'Activo'}),
    'noar': ('ok', {'pt': 'No ar', 'en': 'Live', 'es': 'En línea'}),
    'arquivo': ('', {'pt': 'Arquivo', 'en': 'Archive', 'es': 'Archivo'}),
}
LINK = {
    'site': {'pt': 'Site', 'en': 'Website', 'es': 'Sitio'},
    'docs': {'pt': 'Documentação', 'en': 'Docs', 'es': 'Documentación'},
    'releases': {'pt': 'Versões', 'en': 'Releases', 'es': 'Versiones'},
    'codigo': {'pt': 'Código', 'en': 'Code', 'es': 'Código'},
    'base': {'pt': 'RadioFoundry', 'en': 'RadioFoundry', 'es': 'RadioFoundry'},
}

TXT = {
    'pt': {
        'title': 'Rádio PU2TQF',
        'description': 'Firmwares abertos para rádios portáteis, hotspots de voz digital e sites de radioescuta de Fernando Moretes, PU2TQF.',
        'pilula': '<b>Grátis e aberto</b> · português, inglês e espanhol',
        'h1': 'Rádio aberto, <span class="grad">feito por radioamador</span>',
        'lead': 'Firmwares para rádios portáteis, hotspots de voz digital e sites de radioescuta de Fernando Moretes, PU2TQF. Código aberto, documentação em três idiomas e nada para comprar.',
        'b1': 'Ver os firmwares', 'b2': 'GitHub',
        'notas': ['Código aberto', 'Backup antes de gravar', 'Sem rastreadores'],
        'palco_alt': 'Dois rádios portáteis em 3D, lado a lado, com as telas da Hacked Edition acesas.',
        'num': ['firmwares de rádio', 'projetos de hotspot', 'sites de escuta e dados', 'idiomas em todo lugar'],
        'seg_t': 'Só transmite onde o radioamador pode',
        'seg_p': '<strong>Os firmwares da Hacked Edition travam o PTT em faixas de radioamador.</strong> De fábrica a região é o Brasil (144 a 148 e 430 a 440 MHz). Desde a Mini 0.6 e a UV-32 hx3, um ajuste de <strong>região de radioamador</strong> troca a tabela (UIT R1, R2 ou R3), com aviso para confirmar. Toda região é só radioamador: fora das faixas o rádio só escuta, e não existe ajuste que mude isso.',
        'seg_l': ['Opere só dentro da sua licença. No Brasil, isso é o certificado e o indicativo da Anatel.', 'Pedidos para liberar outras faixas ficam fora dos projetos.'],
        'autor_k': 'Autor', 'autor_t': 'Fernando Moretes, PU2TQF',
        'autor_p': 'Radioamador e arquiteto de soluções. Os projetos nascem do uso no dia a dia e ficam abertos para quem quiser usar, estudar e melhorar.',
        'ch_t': 'Achou um problema ou tem uma ideia?',
        'ch_p': 'Cada projeto tem o seu repositório no GitHub. Abra uma issue lá, em português, inglês ou espanhol.',
        'ch_b': 'Projetos no GitHub',
        'v404_t': 'Página não encontrada', 'v404_p': 'O endereço não existe ou mudou de lugar.', 'v404_b': 'Ver todos os projetos',
    },
    'en': {
        'title': 'PU2TQF Radio',
        'description': 'Open firmware for handheld radios, digital voice hotspots and radio listening sites by Fernando Moretes, PU2TQF.',
        'pilula': '<b>Free and open</b> · Portuguese, English and Spanish',
        'h1': 'Open radio, <span class="grad">made by a ham</span>',
        'lead': 'Firmware for handheld radios, digital voice hotspots and radio listening sites by Fernando Moretes, PU2TQF. Open source, docs in three languages and nothing to buy.',
        'b1': 'See the firmware', 'b2': 'GitHub',
        'notas': ['Open source', 'Backup before flashing', 'No trackers'],
        'palco_alt': 'Two handheld radios in 3D, side by side, with the Hacked Edition screens lit.',
        'num': ['radio firmware projects', 'hotspot projects', 'listening and data sites', 'languages everywhere'],
        'seg_t': 'Transmits only where hams may',
        'seg_p': '<strong>The Hacked Edition firmware locks PTT to amateur bands.</strong> From the factory the region is Brazil (144 to 148 and 430 to 440 MHz). Since Mini 0.6 and UV-32 hx3, an <strong>amateur region</strong> setting switches the table (ITU R1, R2 or R3), with a warning to confirm. Every region is amateur only: outside the bands the radio only listens, and no setting changes that.',
        'seg_l': ['Operate only within your licence; you need an amateur radio licence and callsign to transmit.', 'Requests to unlock other bands are out of scope.'],
        'autor_k': 'Author', 'autor_t': 'Fernando Moretes, PU2TQF',
        'autor_p': 'Radio amateur and solutions architect. The projects come from everyday use and stay open for anyone to use, study and improve.',
        'ch_t': 'Found a problem or have an idea?',
        'ch_p': 'Each project has its own GitHub repository. Open an issue there, in Portuguese, English or Spanish.',
        'ch_b': 'Projects on GitHub',
        'v404_t': 'Page not found', 'v404_p': 'This address does not exist or has moved.', 'v404_b': 'See all projects',
    },
    'es': {
        'title': 'Radio PU2TQF',
        'description': 'Firmware abierto para radios portátiles, hotspots de voz digital y sitios de radioescucha de Fernando Moretes, PU2TQF.',
        'pilula': '<b>Gratis y abierto</b> · portugués, inglés y español',
        'h1': 'Radio abierto, <span class="grad">hecho por un radioaficionado</span>',
        'lead': 'Firmware para radios portátiles, hotspots de voz digital y sitios de radioescucha de Fernando Moretes, PU2TQF. Código abierto, documentación en tres idiomas y nada que comprar.',
        'b1': 'Ver el firmware', 'b2': 'GitHub',
        'notas': ['Código abierto', 'Copia de seguridad antes de grabar', 'Sin rastreadores'],
        'palco_alt': 'Dos radios portátiles en 3D, lado a lado, con las pantallas de la Hacked Edition encendidas.',
        'num': ['firmware de radio', 'proyectos de hotspot', 'sitios de escucha y datos', 'idiomas en todas partes'],
        'seg_t': 'Solo transmite donde el radioaficionado puede',
        'seg_p': '<strong>El firmware Hacked Edition limita el PTT a bandas de radioaficionado.</strong> De fábrica la región es Brasil (144 a 148 y 430 a 440 MHz). Desde la Mini 0.6 y la UV-32 hx3, un ajuste de <strong>región de radioaficionado</strong> cambia la tabla (UIT R1, R2 o R3), con un aviso para confirmar. Toda región es solo de radioaficionado: fuera de las bandas el radio solo escucha, y ningún ajuste lo cambia.',
        'seg_l': ['Opere solo dentro de su licencia; para transmitir necesita la licencia y el indicativo de radioaficionado.', 'Los pedidos para liberar otras bandas quedan fuera de los proyectos.'],
        'autor_k': 'Autor', 'autor_t': 'Fernando Moretes, PU2TQF',
        'autor_p': 'Radioaficionado y arquitecto de soluciones. Los proyectos nacen del uso diario y quedan abiertos para quien quiera usarlos, estudiarlos y mejorarlos.',
        'ch_t': '¿Encontró un problema o tiene una idea?',
        'ch_p': 'Cada proyecto tiene su repositorio en GitHub. Abra un issue allí, en portugués, inglés o español.',
        'ch_b': 'Proyectos en GitHub',
        'v404_t': 'Página no encontrada', 'v404_p': 'La dirección no existe o cambió de lugar.', 'v404_b': 'Ver todos los proyectos',
    },
}


def tr(v, lang):
    return v[lang] if isinstance(v, dict) else v


def cartao(p, lang):
    nome = html.escape(tr(p['nome'], lang))
    cls, rot = STATUS[p['status']]
    selo = '<span class="selo%s">%s</span>' % (' ' + cls if cls else '', rot[lang])
    principal = p['links'][0][1]
    img = ''
    if p.get('img'):
        img = ('<a class="projeto-img%s" href="%s" rel="noopener" target="_blank" tabindex="-1" aria-hidden="true">'
               '<picture><source type="image/webp" srcset="img/cards/%s.webp">'
               '<img src="img/cards/%s.jpg" width="800" height="500" alt="%s" loading="lazy" decoding="async"></picture></a>') % (
            ' pixel' if p.get('pixel') else '', principal, p['img'], p['img'], html.escape(tr(p['alt'], lang)))
    links = ''.join('<li><a href="%s" rel="noopener" target="_blank">%s</a></li>' % (u, LINK[k][lang]) for k, u in p['links'])
    return ('<article class="recurso projeto%s" data-revelar>%s<div class="projeto-corpo"><div class="projeto-topo"><h3>'
            '<a href="%s" rel="noopener" target="_blank">%s</a></h3>%s</div><p>%s</p><ul class="projeto-links">%s</ul></div></article>') % (
        '' if img else ' sem-img', img, principal, nome, selo, html.escape(tr(p['desc'], lang)), links)


def pagina(dados, lang):
    t = TXT[lang]
    total = [len(s['projetos']) for s in dados['secoes']]
    out = ['---', 'title: ' + t['title'], 'description: ' + t['description'], 'nav: inicio', 'wide: yes',
           'head: <link rel="stylesheet" href="css/hub.css">', '---',
           '<section class="hero-cine hub-hero">',
           '<div class="aurora" aria-hidden="true"><i></i><i></i><i></i></div>',
           '<div class="grade-fundo" aria-hidden="true"></div>',
           '<div class="hero-in">',
           '<div class="hero-txt">',
           '<a class="pilula" href="#firmwares"><span class="pulso" aria-hidden="true"></span><span>%s</span>%s</a>' % (t['pilula'], SETA),
           '<h1>%s</h1>' % t['h1'],
           '<p class="lead">%s</p>' % t['lead'],
           '<div class="acoes"><a class="botao principal grande" href="#firmwares">%s</a>'
           '<a class="botao grande" href="https://github.com/fernandofatech" rel="noopener" target="_blank">%s%s</a></div>' % (t['b1'], GH, t['b2']),
           '<ul class="hero-nota">%s</ul>' % ''.join('<li>%s%s</li>' % (CHECK, n) for n in t['notas']),
           '</div>',
           '<div class="palco"><div class="palco-in"><picture><source type="image/avif" srcset="img/hero/banner-duo.avif">'
           '<source type="image/webp" srcset="img/hero/banner-duo.webp"><img src="img/hero/banner-duo.jpg" width="1100" height="629" '
           'alt="%s" fetchpriority="high"></picture></div></div>' % html.escape(t['palco_alt']),
           '</div>',
           '<div class="numeros" data-revelar-grupo>%s</div>' % ''.join(
               '<div class="numero" data-revelar><b data-contar="%d">%d</b><span>%s</span></div>' % (n, n, rot)
               for n, rot in zip(total + [3], t['num'])),
           '</section>', '']
    for s in dados['secoes']:
        out += ['<section class="faixa" id="%s">' % s['id'],
                '<div class="faixa-tit" data-revelar><p class="kicker">%s</p><h2>%s</h2><p>%s</p></div>' % (
                    tr(s['kicker'], lang), tr(s['titulo'], lang), tr(s['texto'], lang)),
                '<div class="recursos projetos%s" data-revelar-grupo>' % (' quatro' if len(s['projetos']) == 4 else '')]
        out += [cartao(p, lang) for p in s['projetos']]
        out += ['</div>', '</section>', '']
        if s['id'] == 'firmwares':
            out += ['<section class="faixa">', '<div class="seguranca" data-revelar>',
                    '<span class="selo-faixa" aria-hidden="true">%s</span>' % ESCUDO,
                    '<div>', '<h2>%s</h2>' % t['seg_t'], '<p>%s</p>' % t['seg_p'],
                    '<div class="faixas-tx"><span>144-148 MHz</span><span>430-440 MHz</span><span class="rx">BR · R1 · R2 · R3</span></div>',
                    '<ul>%s</ul>' % ''.join('<li>%s</li>' % x for x in t['seg_l']), '</div>', '</div>', '</section>', '']
    out += ['<section class="faixa" id="autor">',
            '<div class="faixa-tit" data-revelar><p class="kicker">%s</p><h2>%s</h2><p>%s</p></div>' % (
                t['autor_k'], t['autor_t'], t['autor_p']),
            '<div class="grade" data-revelar-grupo>']
    out += ['<a class="cartao" href="%s" rel="noopener me" target="_blank" data-revelar><h3>%s</h3><p>%s</p></a>' % (
        a['url'], html.escape(a['nome']), html.escape(tr(a['desc'], lang))) for a in dados['autor']]
    out += ['</div>', '</section>', '',
            '<section class="faixa">', '<div class="chamada" data-revelar>',
            '<div class="aurora" aria-hidden="true"><i></i><i></i></div>',
            '<h2>%s</h2>' % t['ch_t'], '<p>%s</p>' % t['ch_p'],
            '<div class="acoes"><a class="botao principal grande" href="https://github.com/fernandofatech?tab=repositories" '
            'rel="noopener" target="_blank">%s%s</a></div>' % (GH, t['ch_b']),
            '</div>', '</section>', '']
    return '\n'.join(out)


def pagina_404(lang):
    t = TXT[lang]
    return '\n'.join(['---', 'title: ' + t['v404_t'], 'description: ' + t['v404_p'], 'nav: none', '---',
                      '# ' + t['v404_t'], '', t['v404_p'], '',
                      '<p><a class="botao principal" href="index.html">%s</a></p>' % t['v404_b'], ''])


def main():
    dados = json.load(open(os.path.join(SITE, 'projetos.json'), encoding='utf-8'))
    for lang in LANGS:
        d = os.path.join(SITE, 'src', '' if lang == 'pt' else lang)
        os.makedirs(d, exist_ok=True)
        for nome, txt in (('index.md', pagina(dados, lang)), ('404.md', pagina_404(lang))):
            if chr(0x2014) in txt:
                raise SystemExit('travessão em %s/%s' % (lang, nome))
            open(os.path.join(d, nome), 'w', encoding='utf-8').write(txt)
    print('páginas escritas: index.md e 404.md em pt, en e es')


if __name__ == '__main__':
    main()
