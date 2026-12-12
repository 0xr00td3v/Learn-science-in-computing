import runpy, pathlib, sys
p = pathlib.Path(__file__).resolve()
m = next(c for d in p.parents for c in d.glob("*/motor/roadmap.py"))
sys.argv = [str(m), str(p.parent)] + sys.argv[1:]; runpy.run_path(str(m), run_name="__main__")
