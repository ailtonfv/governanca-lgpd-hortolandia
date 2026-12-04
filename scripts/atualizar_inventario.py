"""Correções pontuais de carga: plano externo, transação única e autoria do sistema."""
from copy import deepcopy
from sqlalchemy import select
from sqlalchemy.orm import Session
from scripts.carga_inventario import validar_destino, ORIGEM
from app import rev22_form1 as rev
from app.comandos import abrir_comando, fechar_comando
from app.eventos import registrar_evento, registrar_auditoria
from app.modelos import Registro, RascunhoForm1Integral, ConferenciaInternaForm1Integral
from app.rascunho_form1_integral import _lacre, _ciclo


def atualizar(motor, plano, *, teste=False):
    """Não apresenta nem confirma; preserva a pessoa/data do último salvamento humano.

    A correção tem autor sistema e data própria no evento e na auditoria, com
    conteúdo anterior e posterior. Não simula sessão ou salvamento de um APA.
    """
    validar_destino(motor, teste=teste)
    defs = rev.definicoes()
    itens = plano['alteracoes']
    protegidos = set(plano['protegidos'])
    ids = [i['registro_id'] for i in itens]
    if len(ids) != len(set(ids)) or set(ids) & protegidos:
        raise ValueError('Registro repetido ou protegido no plano.')
    with Session(motor) as s, s.begin():
        # Ordem estável e bloqueio dos rascunhos, inclusive os protegidos.
        rows = {r.registro_id:r for r in s.scalars(select(RascunhoForm1Integral)
            .where(RascunhoForm1Integral.registro_id.in_(sorted(set(ids)|protegidos)))
            .order_by(RascunhoForm1Integral.registro_id).with_for_update())}
        if set(rows) != set(ids)|protegidos:
            raise ValueError('Registro do plano não encontrado.')
        cmd, repeticao = abrir_comando(s, plano['comando_id'], 'atualizar_importacao_form1',
                                     plano, 'sistema', 'importador_inventario')
        if repeticao is not None:
            if not repeticao.get('permitido'): raise ValueError(repeticao['motivo'])
            return repeticao
        antes_protegidos={k:deepcopy(rows[k].conteudo) for k in protegidos}
        resultado=[]
        for ordem, item in enumerate(itens, 1):
            r=rows[item['registro_id']]
            reg=s.scalar(select(Registro).where(Registro.id==r.registro_id).with_for_update())
            if (r.versao_rascunho != item['versao'] or r.lacre_conteudo != item['lacre']
                    or _lacre(r.conteudo) != r.lacre_conteudo):
                raise ValueError('Conteúdo alterado depois da preparação; atualização recusada.')
            if reg.estado_atual != 'em_andamento' or s.get(ConferenciaInternaForm1Integral,reg.id):
                raise ValueError('Registro apresentado ou indisponível; atualização recusada.')
            anterior=deepcopy(r.conteudo); novo=deepcopy(anterior)
            for grupo in ('respostas','complementos'):
                for key,value in item.get(grupo,{}).items():
                    if key not in defs: raise ValueError('Campo desconhecido.')
                    if grupo=='respostas': value=rev.validar(defs[key],value)
                    elif value is not None and (not isinstance(value,str) or len(value)>2000):
                        raise ValueError('Complemento inválido.')
                    if value is None: novo.setdefault(grupo,{}).pop(key,None)
                    else: novo.setdefault(grupo,{})[key]=value
            for key,value in item.get('respostas',{}).items():
                if value not in (None,'',[]) and not rev.ativa(key,novo['respostas']):
                    raise ValueError('Pergunta inativa no plano de atualização.')
            from app.opcao_outro import validar_outro
            for ajuste in item.get('conjuntos', []):
                bloco = str(ajuste['bloco'])
                conjuntos = novo.get('conjuntos_rev22', {}).get(bloco, [])
                encontrados = [c for c in conjuntos if c['id'] == ajuste['id']]
                if len(encontrados) != 1:
                    raise ValueError('Conjunto não encontrado; atualização recusada.')
                conjunto = encontrados[0]
                for grupo in ('respostas', 'complementos'):
                    for key, value in ajuste.get(grupo, {}).items():
                        if key not in defs or str(defs[key]['block']) != bloco:
                            raise ValueError('Campo fora do bloco do conjunto.')
                        if grupo == 'respostas':
                            value = rev.validar(defs[key], value)
                        elif value is not None and (not isinstance(value, str) or len(value) > 2000):
                            raise ValueError('Complemento inválido.')
                        if value is None:
                            conjunto.setdefault(grupo, {}).pop(key, None)
                        else:
                            conjunto.setdefault(grupo, {})[key] = value
                contexto = {**novo['respostas'], **conjunto['respostas']}
                for key in set(ajuste.get('respostas', {})) | set(ajuste.get('complementos', {})):
                    if contexto.get(key) not in (None, '', []) and not rev.ativa(key, contexto):
                        raise ValueError('Pergunta inativa no conjunto.')
                    if defs[key]['kind'] in ('single', 'multi'):
                        validar_outro(contexto.get(key), conjunto.get('complementos', {}).get(key, ''), 'F1-'+key)
            # Mesmo validador do salvamento, sem alterar campos fora do plano.
            for key in set(item.get('respostas',{}))|set(item.get('complementos',{})):
                q=defs[key]
                if q['kind'] in ('single','multi'):
                    validar_outro(novo['respostas'].get(key),novo.get('complementos',{}).get(key,''),'F1-'+key)
            novo['revisao_22']['catalogo_sha256']=rev.LACRE
            r.conteudo=novo; r.versao_rascunho+=1; r.lacre_conteudo=_lacre(novo)
            detalhe={'origem':ORIGEM,'registro_id':reg.id,'versao_anterior':item['versao'],
                'versao_rascunho':r.versao_rascunho,'conteudo_anterior':anterior,
                'conteudo_rev22':novo,'lacre_conteudo':r.lacre_conteudo,
                'salvamento_humano_preservado':True,'motivo_autorizacao':plano.get('motivo_autorizacao')}
            ev=registrar_evento(s,cmd,'registro',reg.codigo_lgpd,'atualizar_importacao_form1',
                detalhe,registro_id=reg.id,ciclo_id=_ciclo(s,reg).id,
                ordem_no_comando=ordem,versao_esquema_evento=2)
            reg.sequencia_atual=ev.sequencia_cadeia
            registrar_auditoria(s,'atualizar_importacao_form1','sistema','importador_inventario',
                {'origem':ORIGEM,'registro_id':reg.id,'evento':ev.id},comando_id=cmd.id)
            resultado.append({'registro_id':reg.id,'versao':r.versao_rascunho})
        assert all(rows[k].conteudo==v for k,v in antes_protegidos.items())
        return fechar_comando(cmd,{'permitido':True,'registros':resultado})


def complementar_autorizacao(motor, comando_origem, motivo, *, teste=False):
    """Acrescenta autorização ao histórico; nunca altera o evento já lacrado."""
    from app.modelos import Evento
    validar_destino(motor,teste=teste)
    if not isinstance(motivo,str) or not motivo.strip():raise ValueError('Motivo obrigatório.')
    with Session(motor) as s,s.begin():
        eventos=list(s.scalars(select(Evento).where(Evento.comando_id==comando_origem,
            Evento.tipo_evento=='atualizar_importacao_form1').order_by(Evento.registro_id)))
        if not eventos:raise ValueError('Correção de origem não encontrada.')
        cmd,rep=abrir_comando(s,comando_origem+'-AUT','autorizar_correcao_importacao',
            {'comando_origem':comando_origem,'motivo':motivo},'sistema','importador_inventario')
        if rep is not None:
            if not rep.get('permitido'):raise ValueError(rep['motivo'])
            return rep
        for ordem,origem in enumerate(eventos,1):
            reg=s.scalar(select(Registro).where(Registro.id==origem.registro_id).with_for_update())
            ev=registrar_evento(s,cmd,'registro',reg.codigo_lgpd,'autorizar_correcao_importacao',
                {'evento_origem_id':origem.id,'motivo_autorizacao':motivo},registro_id=reg.id,
                ciclo_id=origem.ciclo_id,ordem_no_comando=ordem)
            reg.sequencia_atual=ev.sequencia_cadeia
        registrar_auditoria(s,'autorizar_correcao_importacao','sistema','importador_inventario',
            {'comando_origem':comando_origem,'motivo':motivo},comando_id=cmd.id)
        return fechar_comando(cmd,{'permitido':True,'quantidade':len(eventos)})
