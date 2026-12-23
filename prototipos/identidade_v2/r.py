import sys,subprocess
from playwright.sync_api import sync_playwright
D={'d':16.2,'f':18.2,'h':13.4}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']); g=b.new_page(viewport={'width':1080,'height':1920}); g.on('pageerror',lambda e:print('ERR',e)); g.goto('file:///tmp/pv2/i.html'); g.wait_for_timeout(1200)
    if sys.argv[1]=='still':
        for a in sys.argv[2:]:
            q,t=a[0],float(a[1:]); g.evaluate(f"draw('{q}',{t})"); g.wait_for_timeout(150); g.screenshot(path=f'st_{a}.jpg',type='jpeg',quality=92)
    else:
        q=sys.argv[2]; ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',f'v_{q}.mp4'],stdin=subprocess.PIPE)
        for f in range(round(D[q]*30)):
            g.evaluate(f"draw('{q}',{f/30})"); ff.stdin.write(g.screenshot(type='jpeg',quality=93))
        ff.stdin.close(); assert ff.wait()==0; print(q)
    b.close()
