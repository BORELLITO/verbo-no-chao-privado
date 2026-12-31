# traz o main (motores, regras, contratos trocados) para o ramo de teste; os planos em obra ficam em /tmp/v5/planos
M=/home/claude/verbo-no-chao-privado; cd /tmp/v5/ramo
for n in 46 47 $(seq 49 87); do for t in arte som; do f=${t}_E$n.json; [ -f contracts/$f ] && [ -d /tmp/v5/planos ] && [ -f /tmp/v5/var/sinc_ok ] && cp -u contracts/$f /tmp/v5/planos/; done; done
(cd $M && git ls-files | grep -v -e '^run/' -e lab-capas.yml -e workflows/vnc-arte.yml | tar cf - -T -) | tar xf -
cp /tmp/v5/planos/*.json contracts/; [ -f /tmp/v5/aceitas.json ] && cp /tmp/v5/aceitas.json contracts/vnc_obras_aceitas_v1.json; touch /tmp/v5/var/sinc_ok
if [ -f /tmp/v5/cand/dores_luz/motor.js ]; then cp /tmp/v5/cand/dores_luz/* motores/dores_luz/; export PYTHONPATH=$PWD; python -m motores.travas selar dores_luz "TESTE: vitral com a janela maior (tela cheia)" >/dev/null; python -m motores.identidade testar DORES E51 "vitral: janela maior, para a pintura ocupar o video" >/dev/null; fi
