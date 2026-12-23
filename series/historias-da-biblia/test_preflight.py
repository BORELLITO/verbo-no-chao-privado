import copy,unittest
from preflight import validate

A, B, C, D = (x*64 for x in 'abcd')
M = dict(episodio=2,titulo="Exemplo de teste",passagem="Lucas 2",roteiro_sha256=A,
 pre_voz=dict(roteiro_sha256=A,evidencia="fictícia"),
 geracao=dict(roteiro_sha256=A,autorizacao="fictícia",direitos_confirmados=True),
 capa_sha256=C,legenda_post_sha256=D,
 video=dict(sha256=B,duracao_s=65,largura=720,altura=1280,qa="fictícia",cta_inicio_s=60.5,ultima_fala_s=59.8,ultima_legenda_s=60.1),
 licencas=dict(voz="fictícia",trilha="fictícia",imagens="fictícia",efeitos="fictícia"),
 aprovacao=dict(video_sha256=B,evidencia="fictícia"),
 publicacao=dict(destino="kwai",video_sha256=B,capa_sha256=C,legenda_post_sha256=D,autorizacao="fictícia",verificacao_sem_duplicata="fictícia"))

class Workflow(unittest.TestCase):
    def test_etapas(self):
        for stage in ('roteiro','pre-voz','revisao','publicacao'):
            self.assertEqual(validate(M,stage),[])
    def test_cta_em_cima_da_legenda_bloqueia(self):
        m=copy.deepcopy(M); m['video']['cta_inicio_s']=60
        self.assertIn('CTA depois de fala e legenda',validate(m,'publicacao'))
    def test_licenca_de_voz_ausente_bloqueia(self):
        m=copy.deepcopy(M); m['licencas'].pop('voz')
        self.assertIn('evidências de direitos',validate(m,'publicacao'))
    def test_capa_nova_pede_nova_autorizacao(self):
        m=copy.deepcopy(M); m['capa_sha256']=A
        self.assertIn('autorização do pacote exato',validate(m,'publicacao'))
    def test_revisao_nao_e_publicacao(self):
        m=copy.deepcopy(M); m.pop('publicacao')
        self.assertEqual(validate(m,'revisao'),[])
        self.assertIn('destino específico',validate(m,'publicacao'))
    def test_roteiro_novo_reprova_pre_voz(self):
        m=copy.deepcopy(M); m['roteiro_sha256']=B
        self.assertIn('pré-voz vinculada ao roteiro',validate(m,'pre-voz'))
    def test_gasto_nao_e_licenca(self):
        m=copy.deepcopy(M); m['geracao']['direitos_confirmados']=1
        self.assertIn('direitos da conta e da voz',validate(m,'pre-voz'))
    def test_extremos_de_duracao(self):
        for t in [60.9,65.1,float('nan')]:
            m=copy.deepcopy(M); m['video']['duracao_s']=t
            self.assertIn('61–65 segundos com CTA',validate(m,'revisao'))
    def test_duplicata_pendente_bloqueia(self):
        m=copy.deepcopy(M); m['publicacao']['verificacao_sem_duplicata']=''
        self.assertIn('busca por duplicata no destino',validate(m,'publicacao'))
    def test_aprovacao_de_outra_versao_bloqueia(self):
        m=copy.deepcopy(M); m['aprovacao']['video_sha256']=A
        self.assertIn('aprovação do vídeo exato',validate(m,'publicacao'))

if __name__=='__main__': unittest.main()
