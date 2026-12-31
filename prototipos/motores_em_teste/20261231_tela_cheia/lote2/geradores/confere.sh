# confere.sh EP RUN : baixa o video, mede som e sincronia, gera folhas de 1 quadro por segundo
EP=$1; ID=$2; D=/tmp/v5/var/f$EP; mkdir -p $D; cd /home/claude/verbo-no-chao-privado
for i in $(seq 1 160); do s=$(gh api repos/BORELLITO/verbo-no-chao-privado/actions/runs/$ID --jq '"\(.status) \(.conclusion)"'); case "$s" in completed*) break;; esac; sleep 15; done; echo "$s"
python tools/vnc_extrair_log.py $ID $D 2>&1 | grep -E "^OK|AUSENTE|AUDIO_QA|COVER_GATE" | cut -c1-230; K=$(gh api repos/BORELLITO/verbo-no-chao-privado/actions/runs/$ID/jobs --jq '.jobs[0].id'); gh api repos/BORELLITO/verbo-no-chao-privado/actions/jobs/$K/logs > $D/raw.txt; grep -oE 'VNC_SOM \{.*' $D/raw.txt | head -1; grep -E "VNC_MOTOR_AVISO|VNC_ABERTURA" $D/raw.txt | grep -v "36;1m" | cut -c30-250 | head; grep -o 'VNC_TIMING {.*' $D/raw.txt | head -1 | cut -c12- > $D/timing.json
sed -e "s#final/video.mp4#$D/video.mp4#" -e "s#open('timing.json')#open('$D/timing.json')#" /tmp/v5/t28/sync.py > $D/sync.py; python $D/sync.py
ffmpeg -v error -y -i $D/video.mp4 -vf "fps=1,scale=212:377,tile=9x4" $D/s%d.jpg
