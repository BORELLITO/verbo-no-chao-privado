# tela.sh EP : quadros de teste no ramo; resultado em /tmp/v5/lab/EP (A.jpg cenas, B.jpg passagens). Pode rodar varios ao mesmo tempo
EP=$1; O=/tmp/v5/lab/$EP; REP=repos/BORELLITO/verbo-no-chao-privado
exec 9>/tmp/v5/var/ramo.lock; flock 9
cd /tmp/v5/ramo; bash /tmp/v5/var/sinc.sh; sed -i "s|lab_tela.py E[0-9]*.*$|lab_tela.py $EP $2|" .github/workflows/lab-capas.yml
echo "{\"eps\":[\"$EP\"],\"n\":\"$(date +%s)\"}" > run/lab.json; git add -A; git commit -qm "TESTE isolado: quadros $EP"; git push -q origin HEAD:teste/historias-profundidade; S=$(git rev-parse HEAD)
flock -u 9
for i in $(seq 55); do sleep 10; J=$(gh api "$REP/actions/runs?head_sha=$S" --jq '[.workflow_runs[]|select(.name|test("LAB"))][0]|"\(.id) \(.status) \(.conclusion)"'); [[ $J == *completed* ]] && break; done; echo "$EP $J"; I=${J%% *}
JB=$(gh api $REP/actions/runs/$I/jobs --jq '.jobs[0].id'); gh api $REP/actions/jobs/$JB/logs | grep -E "LIMITES|LAB_OK|Error" | cut -c30-700 | tail -6
A=$(gh api $REP/actions/runs/$I/artifacts --jq '.artifacts[0].id'); rm -rf $O; mkdir -p $O/t; gh api $REP/actions/artifacts/$A/zip > $O/t.zip; cd $O/t; unzip -q ../t.zip; python3 /tmp/v5/lab/fol.py
