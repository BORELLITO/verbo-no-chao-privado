# ramo_full.sh QUADRO EP motor "motivo": monta completo no ramo de teste e confere
Q=$1;EP=$2;MT=$3;WHY=$4;M=/home/claude/verbo-no-chao-privado;exec 9>/tmp/v5/var/ramo.lock;flock 9;cd /tmp/v5/ramo;export PYTHONPATH=$PWD
bash /tmp/v5/var/sinc.sh;python -m motores.travas check;python -m motores.identidade check;python -m motores.travas plano contracts/arte_$EP.json||exit 1
echo "{\"episode\":\"$EP\",\"nonce\":\"$(date +%s)\"}">run/arte.json;git add -A;git commit -qm "TESTE isolado: $EP tela cheia, completo";git push -q origin HEAD:teste/historias-profundidade;S=$(git rev-parse HEAD);flock -u 9
for i in $(seq 20);do sleep 5;I=$(gh api "repos/BORELLITO/verbo-no-chao-privado/actions/runs?head_sha=$S" -q '[.workflow_runs[]|select(.name|test("versao arte"))][0].id // empty');[ -n "$I" ]&&break;done;echo RUN $I;echo $I>/tmp/v5/var/feito/${EP}_run
exec 9>&-;nohup bash /tmp/v5/var/confere.sh $EP $I >/tmp/v5/var/feito/${EP}_rel.txt 2>&1 &
