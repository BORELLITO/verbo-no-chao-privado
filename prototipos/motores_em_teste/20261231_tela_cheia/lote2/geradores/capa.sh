# capa.sh EP : monta so a capa no ramo de teste -> /tmp/v5/lab/capa_EP.jpg
EP=$1;REP=repos/BORELLITO/verbo-no-chao-privado;exec 9>/tmp/v5/var/ramo.lock;flock 9;cd /tmp/v5/ramo;bash /tmp/v5/var/sinc.sh
echo "{\"episode\":\"$EP\",\"only\":\"capa\",\"nonce\":\"$(date +%s)\"}">run/arte.json;git add -A;git commit -qm "TESTE isolado: capa $EP";git push -q origin HEAD:teste/historias-profundidade;S=$(git rev-parse HEAD);flock -u 9
for i in $(seq 60);do sleep 10;J=$(gh api "$REP/actions/runs?head_sha=$S" -q '[.workflow_runs[]|select(.name|test("versao arte"))][0]|"\(.id) \(.status) \(.conclusion)"');[[ $J == *completed* ]]&&break;done;echo "$EP $J";I=${J%% *}
JB=$(gh api $REP/actions/runs/$I/jobs -q '.jobs[0].id');gh api $REP/actions/jobs/$JB/logs | grep -E "VNC_CAPA|COVER|Error|REPROV" | grep -v '36;1m' | cut -c30-400|tail -6
A=$(gh api $REP/actions/runs/$I/artifacts -q '.artifacts[0].id');T=$(mktemp -d /tmp/v5/lab/c.XXXX);gh api $REP/actions/artifacts/$A/zip >$T/z.zip;unzip -qo $T/z.zip -d $T;F=$(find $T -name '*capa*.jpg' -o -name '*cover*.jpg'|head -1);find $T -type f|head;[ -n "$F" ]&&cp $F /tmp/v5/lab/capa_$EP.jpg
