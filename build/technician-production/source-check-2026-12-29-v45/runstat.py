"""Current status of every entry of run 90 for the tests of this list (read only)."""
import sys,json,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../../testing-tools'); from tms_client import TMS
t=TMS(log_path='/tmp/claude-0/s/009377708766/scratchpad/ops-r.jsonl'); print([m for m in dir(t) if m[0]!='_'])
