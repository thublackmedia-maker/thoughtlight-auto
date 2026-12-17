import sys, importlib, cairocffi as cairo
m = importlib.import_module(sys.argv[1])
ts=[float(x) for x in sys.argv[2].split(',')]
for i,t in enumerate(ts):
    surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,m.W,m.H); ctx=cairo.Context(surf); m.frame(ctx,t,{}); surf.write_to_png(f'still_{i:02d}.png')
