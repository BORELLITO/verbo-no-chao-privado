# mini.sh EP... : uma folha por video (1 quadro por segundo, 14 por linha) + capa ao lado
for e in $*; do D=/tmp/v5/var/f$e; ffmpeg -v error -y -i $D/video.mp4 -vf "fps=1,scale=140:249,tile=14x5" -frames:v 1 $D/m.jpg; python3 - $D <<'P'
import sys
from PIL import Image
d=sys.argv[1];a=Image.open(d+'/m.jpg');c=Image.open(d+'/capa.jpg').resize((560,996));S=Image.new('RGB',(a.width,a.height));S.paste(a);S.save(d+'/m.jpg',quality=88);c.save(d+'/c.jpg',quality=88)
P
done
