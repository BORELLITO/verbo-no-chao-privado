import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import wave

from PIL import Image, ImageDraw
import montagem_v3 as v
import preflight


class MontagemTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        names = ['macro','lago','barco','proa','ficha']
        assets = {}
        for i,k in enumerate(names):
            bg = Image.new('RGBA',(80,100),(25*i,55,74,255 if i not in (2,3) else 0))
            if i in (2,3):
                ImageDraw.Draw(bg).rectangle((5,30,70,82),fill=(90+i,61,43,255))
            name=self.root / (k+'.png')
            bg.save(name)
            assets[k]=self.asset(name)
        aud=self.root/'guia.wav'
        with wave.open(str(aud),'wb') as f:
            f.setparams((1,2,24000,0,'NONE','not compressed'))
            f.writeframes(bytes(48000))
        assets['guia']={**self.asset(aud),'tipo':'audio'}
        def layer(k,p,rect,mov):
            return dict(id=k,asset=k,papel=p,rect=rect,mov=mov)
        self.manifest=dict(motor=v.MODE,projeto='verbo-no-chao',estado='PREVIA_INTERNA',
                           escopo='teste',publicacao_autorizada=False,resolucao=[720,1280],
                           fps=60,quadros=48,assets=assets,audio='guia',titulo='Teste de estrutura',
                           passagem='Marcos 4',pergunta='O que mudou?',entrega='mudança demonstrada',
                           planos=[
                               dict(id='s1',modo='macro',inicio=0,fim=8,funcao='contextualiza',
                                   camadas=[layer('macro','fundo',[0,0,1,1],[0,0])]),
                               dict(id='s2',modo='cenario',inicio=8,fim=18,funcao='situa pessoas',
                                   camadas=[layer('lago','fundo',[0,0,1,1],[0,0]),
                                             layer('barco','sujeito',[.1,.3,.8,.5],[.06,0]),
                                             layer('proa','frente',[0,.5,1,.5],[.1,.12])]),
                               dict(id='s3',modo='ficha',inicio=18,fim=48,wipe='proa',funcao='identifica coisa',
                                   camadas=[layer('ficha','peça',[.2,.3,.6,.5],[.07,-.02])],
                                   marcas=[dict(camada='ficha',uv=[.5,.7],texto='DETALHE')],
                                   legendas=[dict(inicio=23,fim=46,texto='Um detalhe.')]),
                           ])

    def asset(self,file):
        return dict(projeto='verbo-no-chao',tipo='imagem',path=file.name,sha256=v.digest(file),
                    origem='fixture sintética local',direitos='PENDENTES')

    def test_valida(self):
        self.assertEqual(v.validate(self.manifest,self.root),[])

    def test_bloqueia_projeto_e_publicacao(self):
        self.manifest.update(projeto='outro',publicacao_autorizada=True)
        r=v.validate(self.manifest,self.root)
        self.assertIn('projeto/perfil incorreto',r)
        self.assertIn('motor V3 só exporta prévia interna',r)

    def test_bloqueia_bytes_trocados(self):
        (self.root/'macro.png').write_bytes(b'outro arquivo')
        self.assertTrue(any('hash divergente' in s for s in v.validate(self.manifest,self.root)))

    def test_bloqueia_camada_de_outro_motor(self):
        self.manifest['assets']['proa']['projeto']='outro'
        self.assertTrue(any('proa: projeto' in s for s in v.validate(self.manifest,self.root)))

    def test_bloqueia_zoom_identico(self):
        for layer in self.manifest['planos'][1]['camadas']:
            layer['mov']=[0,0]
        self.assertTrue(any('movimentos distintos' in s for s in v.validate(self.manifest,self.root)))

    def test_bloqueia_marca_sem_ancora(self):
        self.manifest['planos'][-1]['marcas'][0]['camada']='fantasma'
        self.assertTrue(any('sem âncora' in s for s in v.validate(self.manifest,self.root)))

    def test_bloqueia_tipos_invalidos(self):
        self.manifest['planos'][0]['legendas']='incorreto'
        self.assertTrue(any('legendas devem ser lista' in s for s in v.validate(self.manifest,self.root)))

    def test_bloqueia_lacuna(self):
        self.manifest['planos'][1]['inicio']=9
        self.assertTrue(any('lacuna' in s for s in v.validate(self.manifest,self.root)))

    def test_narrativa_de_episodio_nao_passa_como_teste_curto(self):
        self.manifest['escopo']='episodio'
        r=v.validate(self.manifest,self.root)
        self.assertIn('arco incompleto ou fora de ordem',r)
        self.assertIn('episódio curto: 61 a 65 s',r)

    def test_previa_nao_passa_na_saida_de_publicacao(self):
        m=dict(video=dict(perfil=v.MODE,estado='PREVIA_INTERNA'))
        self.assertIn('prévia interna não é master',preflight.validate(m,'publicacao'))
        self.assertIn('V3 exige master separado e evidência de QA integral',
                      preflight.validate(m,'publicacao'))

    @unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'), 'FFmpeg/FFprobe ausentes')
    def test_cli_renderiza_verifica_e_nao_sobrescreve(self):
        plan=self.root/'plano.json'; out=self.root/'saida.mp4'
        plan.write_text(json.dumps(self.manifest),encoding='utf-8')
        args=[sys.executable,str(Path(v.__file__).resolve()),str(plan),'--saida',str(out)]
        done=subprocess.run(args,capture_output=True,text=True,check=True)
        receipt=json.loads(done.stdout)
        self.assertEqual(receipt,json.loads(out.with_suffix('.recibo.json').read_text()))
        self.assertEqual(receipt['quadros'],48)
        self.assertEqual(receipt['video_sha256'],v.digest(out))
        self.assertFalse(receipt['publicacao_autorizada'])
        self.assertEqual(set(v.track(receipt,out,{})),set(v.PASSES))
        self.assertEqual(v.track(receipt,out,{k:'evidência sintética' for k in v.PASSES}),[])
        nope=subprocess.run(args,capture_output=True,text=True)
        self.assertNotEqual(nope.returncode,0)
        self.assertEqual(v.digest(out),receipt['video_sha256'])


if __name__ == '__main__':
    unittest.main()
