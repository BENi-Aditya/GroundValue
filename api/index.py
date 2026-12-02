"""Explicit Vercel Python function entrypoint."""
import sys,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'groundvalue_mvp'))
os.environ['GROUNDVALUE_PUBLIC_WORKSPACE']='1'
from web import app
