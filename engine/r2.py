import sys, os, subprocess, cairocffi as cairo
from film2 import *
sc=sys.argv[1]; dur=DUR[sc]; n=int(round(dur*30)); tmp=f'{sc}.tmp.mp4'
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE)
surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
for i in range(n):
    ctx=cairo.Context(surf); SCENES[sc](ctx,i/30,{}); surf.flush(); p.stdin.write(bytes(surf.get_data()))
p.stdin.close(); 
if p.wait()==0: os.rename(tmp,f'{sc}.mp4')
