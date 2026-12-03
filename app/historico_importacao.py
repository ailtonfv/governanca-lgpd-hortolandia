"""Leitura de correções autorizadas, chamada somente após autorização do Registro."""
from sqlalchemy import select
from app.modelos import Evento


def correcoes_importacao(sessao,registro_id):
    eventos=list(sessao.scalars(select(Evento).where(Evento.registro_id==registro_id,
        Evento.tipo_evento.in_(('atualizar_importacao_form1','autorizar_correcao_importacao')))
        .order_by(Evento.sequencia_cadeia)))
    motivos={e.conteudo['evento_origem_id']:e.conteudo['motivo_autorizacao']
             for e in eventos if e.tipo_evento=='autorizar_correcao_importacao'}
    return [{'data':e.ocorrido_em,'autor':'sistema',
             'motivo':motivos.get(e.id) or e.conteudo.get('motivo_autorizacao') or e.conteudo['origem'],
             'versao':e.conteudo['versao_rascunho']}
            for e in eventos if e.tipo_evento=='atualizar_importacao_form1']
