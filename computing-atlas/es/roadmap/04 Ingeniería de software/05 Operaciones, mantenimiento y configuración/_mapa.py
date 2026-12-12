import runpy, pathlib, sys
p = pathlib.Path(__file__).resolve(); m = next(d / "sistema/motor/roadmap.py" for d in p.parents if (d / "sistema/motor/roadmap.py").exists())
sys.argv = [str(m), str(p.parent)] + sys.argv[1:]; runpy.run_path(str(m), run_name="__main__")
